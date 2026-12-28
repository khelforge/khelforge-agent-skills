"""Read a private sound map and aligned integer PCM WAVs. Print JSON to stdout."""

import argparse
import json
import math
import sys
import wave
from array import array
from fractions import Fraction
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def level(db):
    require(type(db) in (int, float) and -192 <= db <= 0, "Invalid dBFS threshold")
    return 10 ** (db / 20)


def unique_keys(pairs):
    require(len(pairs) == len(dict(pairs)), "Duplicate JSON key")
    return dict(pairs)


def channel_samples(block, width, channels, channel):
    # Align 24-bit values to the high bits of a signed 32-bit integer.
    if width == 3:
        expanded = bytearray(len(block) // 3 * 4)
        for i in range(3):
            expanded[i + 1 :: 4] = block[i::3]
        block = expanded
    samples = array("h" if width == 2 else "i")
    samples.frombytes(block)
    if sys.byteorder != "little":
        samples.byteswap()
    return samples[channel::channels]


def read_block(track, count):
    block = track.readframes(count)
    if len(block) != count * track.getsampwidth() * track.getnchannels():
        raise ValueError("Truncated audio")
    return block


def inspect_version(paths, plan, step, base):
    frames = plan["frames"]
    minimum = plan["gap_frames"]
    findings = []
    offsets = []

    def boundary(frame):
        return math.ceil(frame * step)

    with (
        wave.open(str(base / paths["mix"]), "rb") as mix,
        wave.open(str(base / paths["bed"]), "rb") as bed,
    ):
        for track in (mix, bed):
            require(track.getsampwidth() in (2, 3, 4), "Use signed 16/24/32 bit PCM")
            require(track.getframerate() == plan["sample_rate"], "Wrong sample rate")
            require(track.getnframes() == frames * step, "Wrong audio duration")
            require(1 <= track.getnchannels() <= 8, "Expected one to eight channels")
        require(
            not (base / paths["mix"]).samefile(base / paths["bed"]),
            "Supply an isolated background",
        )
        width = bed.getsampwidth()
        channels = bed.getnchannels()
        threshold = level(plan["quiet_db"]) * (32768 if width == 2 else 2147483648)
        for start, end, policy in plan["regions"]:
            runs = [None] * channels
            leak_found = False
            for frame in range(start, end):
                first = boundary(frame)
                count = boundary(frame + 1) - first
                audio = read_block(mix, count)
                background = read_block(bed, count)
                if (
                    policy == "silence"
                    and not leak_found
                    and audio.count(0) != len(audio)
                ):
                    byte = next(i for i, value in enumerate(audio) if value)
                    sample = byte // mix.getsampwidth()
                    findings.append(
                        dict(
                            issue="silence_leak",
                            frame=frame,
                            sample=first + sample // mix.getnchannels(),
                            channel=sample % mix.getnchannels(),
                        )
                    )
                    leak_found = True
                if policy != "bed":
                    continue
                for channel in range(channels):
                    data = channel_samples(background, width, channels, channel)
                    quiet = max(max(data), -min(data)) <= threshold
                    if quiet and runs[channel] is None:
                        runs[channel] = frame
                    if not quiet or frame + 1 == end:
                        stop = frame + int(quiet)
                        begin = runs[channel]
                        if begin is not None and stop - begin >= minimum:
                            findings.append(
                                dict(
                                    issue="low_background",
                                    channel=channel,
                                    frame=begin,
                                    stop=stop,
                                )
                            )
                        runs[channel] = None

        # Measure isolated transients in the mix, never match dialogue waveforms across dubs.
        for start, expected, end in plan.get("anchors", []):
            width = mix.getsampwidth()
            limit = level(plan["onset_db"]) * (32768 if width == 2 else 2147483648)
            position = boundary(start)
            mix.setpos(position)
            actual = None
            while position < boundary(end):
                count = min(8192, boundary(end) - position)
                audio = read_block(mix, count)
                samples = channel_samples(audio, width, 1, 0)
                hit = next(
                    (i for i, value in enumerate(samples) if abs(value) >= limit), None
                )
                if hit is not None:
                    actual = position + hit // mix.getnchannels()
                    break
                position += count
            if actual is None:
                findings.append(dict(issue="missing_onset", frame=expected))
                continue
            delta = actual - boundary(expected)
            offsets.append(dict(frame=expected, offset_samples=delta))
            if abs(delta) > plan["tolerance_samples"]:
                findings.append(
                    dict(issue="onset_offset", frame=expected, offset_samples=delta)
                )
        change = (
            offsets[-1]["offset_samples"] - offsets[0]["offset_samples"]
            if len(offsets) >= 2
            else None
        )
        return dict(
            mix_channels=mix.getnchannels(),
            bed_channels=channels,
            last_minus_first_offset_samples=change,
            findings=sorted(findings, key=lambda row: row["frame"]),
            offsets=offsets,
        )


def inspect_plan(plan, base):
    for key in ("frames", "sample_rate", "gap_frames"):
        require(type(plan[key]) is int and plan[key] > 0, f"Invalid {key}")
    require(isinstance(plan["fps"], str), "Specify fps as a string")
    fps = Fraction(plan["fps"])
    require(0 < fps <= plan["sample_rate"], "Invalid frame rate")
    step = plan["sample_rate"] / fps
    require((step * plan["frames"]).denominator == 1, "Resolve fractional end sample")
    cursor = 0
    previous = None
    for start, end, policy in plan["regions"]:
        require(
            type(start) is int and type(end) is int and start == cursor < end,
            "Regions must cover the cut in order without gaps or overlaps",
        )
        require(
            policy in ("bed", "quiet", "silence") and policy != previous,
            "Use bed, quiet or silence and merge adjacent identical regions",
        )
        if policy == "silence":
            require(
                (start * step).denominator == (end * step).denominator == 1,
                "Resolve fractional silence boundaries",
            )
        if policy == "bed":
            require(
                end - start >= plan["gap_frames"],
                "A bed region is shorter than the gap threshold",
            )
        previous, cursor = policy, end
    require(cursor == plan["frames"], "Incomplete or oversized regions")
    previous_end = 0
    for start, expected, end in plan.get("anchors", []):
        require(
            all(type(x) is int for x in (start, expected, end))
            and previous_end <= start <= expected < end <= cursor,
            "Invalid or overlapping onset window",
        )
        previous_end = end
        require(
            type(plan["tolerance_samples"]) is int and plan["tolerance_samples"] >= 0,
            "Invalid timing tolerance",
        )
    versions = plan["versions"]
    require(isinstance(versions, dict) and versions, "Missing language versions")
    reports = {}
    for label, paths in versions.items():
        require(
            label.strip() and set(paths) == {"mix", "bed"},
            "Expected a named mix and bed",
        )
        for path in paths.values():
            require((base / path).is_file(), "Each input must be a local file")
        reports[label] = inspect_version(paths, plan, step, base)
    return dict(
        fps=str(fps),
        frames=cursor,
        sample_rate=plan["sample_rate"],
        background_checked=any(region[2] == "bed" for region in plan["regions"]),
        silence_checked=any(region[2] == "silence" for region in plan["regions"]),
        timing_checked=bool(plan.get("anchors")),
        versions=reports,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("map", type=Path)
    args = parser.parse_args()
    try:
        plan = json.loads(
            args.map.read_text(encoding="utf-8"), object_pairs_hook=unique_keys
        )
        report = inspect_plan(plan, args.map.parent)
    except (
        EOFError,
        KeyError,
        OSError,
        TypeError,
        ValueError,
        ZeroDivisionError,
        wave.Error,
    ) as exc:
        print(f"Incomplete check: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(report, indent=2, allow_nan=False))
    return int(any(row["findings"] for row in report["versions"].values()))


if __name__ == "__main__":
    sys.exit(main())
