"""Check a local constant-rate review export with FFmpeg and ffprobe."""

import argparse
from array import array
from fractions import Fraction
import json
import math
from pathlib import Path
import subprocess
import sys


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def probe(path, *fields):
    result = subprocess.run(
        [
            "ffprobe",
            "-v",
            "error",
            "-protocol_whitelist",
            "file",
            "-of",
            "json",
            *fields,
            str(path),
        ],
        capture_output=True,
        check=True,
    )
    require(not result.stderr, "Decoder reported an error")
    return json.loads(result.stdout)


def check_cadence(frames, count, fps, tick):
    require(len(frames) == count, "Decoded frame count mismatch")
    require(0 < tick <= 1 / fps, "Invalid time base")
    previous = -1
    for i, frame in enumerate(frames):
        pts = int(frame["best_effort_timestamp"])
        require(
            pts > previous and abs(pts * tick - i / fps) <= tick / 2,
            f"Unexpected timestamp at frame {i}",
        )
        previous = pts


def regions(items, count):
    intervals = []
    for spec, mode in items:
        start, end = map(int, spec.split(":"))
        require(0 <= start < end <= count, "Invalid frame interval")
        intervals.append((start, end, mode))
    intervals.sort()
    for left, right in zip(intervals, intervals[1:]):
        require(left[1] <= right[0], "Overlapping audio intervals")
    return intervals


def check_audio(stream, count, step, channels, intervals):
    index = 0
    previous = 0
    for i in range(count):
        end = math.ceil((i + 1) * step)
        size = (end - previous) * channels * 4
        data = stream.read(size)
        require(len(data) == size, f"Missing audio at frame {i}")
        previous = end
        if index == len(intervals) or i < intervals[index][0]:
            continue
        _, stop, mode = intervals[index]
        samples = array("f", data)
        if sys.byteorder != "little":
            samples.byteswap()
        require(all(map(math.isfinite, samples)), f"Invalid sample at frame {i}")
        if mode == "silence":
            require(not any(samples), f"Sound in silence at frame {i}")
        else:
            for channel in range(channels):
                require(
                    max(map(abs, samples[channel::channels])) > 0.0001,
                    f"Quiet channel {channel + 1} at frame {i}",
                )
        if i + 1 == stop:
            index += 1
    # AAC decoders can expose padding after the declared track end.
    extra = stream.read(1024 * channels * 4 + 1)
    require(len(extra) <= 1024 * channels * 4, "Excess decoded audio")


def inspect(path, count, fps, size, intervals):
    require(path.is_file(), "Expected a local media file")
    require(count > 0 and fps > 0, "Invalid frame count or rate")
    streams = probe(path, "-show_streams")["streams"]
    (video,) = [
        s
        for s in streams
        if s["codec_type"] == "video" and not s["disposition"]["attached_pic"]
    ]
    (audio,) = [s for s in streams if s["codec_type"] == "audio"]
    require(f"{video['width']}x{video['height']}" == size, "Picture size mismatch")
    require(Fraction(video["avg_frame_rate"]) == fps, "Frame rate mismatch")
    for track in (video, audio):
        unit = Fraction(track["time_base"])
        require(int(track["start_pts"]) == 0, "Track offset")
        require(
            abs(int(track["duration_ts"]) * unit - count / fps) <= unit,
            "Track duration mismatch",
        )
    frames = probe(
        path, "-select_streams", "V:0", "-show_entries", "frame=best_effort_timestamp"
    )
    check_cadence(frames["frames"], count, fps, Fraction(video["time_base"]))
    rate, channels = int(audio["sample_rate"]), int(audio["channels"])
    require(rate >= fps and 1 <= channels <= 8, "Invalid audio layout")
    cmd = [
        "ffmpeg",
        "-nostdin",
        "-v",
        "error",
        "-xerror",
        "-protocol_whitelist",
        "file",
        "-i",
        str(path),
        "-map",
        "0:a:0",
        "-f",
        "f32le",
        "pipe:1",
    ]
    with subprocess.Popen(cmd, stdout=subprocess.PIPE) as proc:
        try:
            check_audio(proc.stdout, count, rate / fps, channels, intervals)
        except BaseException:
            proc.kill()
            raise
        require(proc.wait() == 0, "Audio decode failed")
    return {
        "frames": count,
        "fps": str(fps),
        "size": size,
        "rate": rate,
        "channels": channels,
        "checked_intervals": intervals,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("movie", type=Path)
    parser.add_argument("--size", required=True)
    parser.add_argument("--frames", type=int, required=True)
    parser.add_argument("--fps", type=Fraction, required=True)
    for mode in ("silence", "audible"):
        parser.add_argument("--" + mode, action="append", default=[], metavar="IN:OUT")
    args = parser.parse_args()
    try:
        spans = regions(
            [(v, mode) for mode in ("silence", "audible") for v in getattr(args, mode)],
            args.frames,
        )
        print(
            json.dumps(
                inspect(args.movie.resolve(), args.frames, args.fps, args.size, spans)
            )
        )
    except (
        OSError,
        KeyError,
        TypeError,
        ValueError,
        ZeroDivisionError,
        subprocess.SubprocessError,
    ) as exc:
        parser.exit(1, f"Export check failed. {exc}\n")


if __name__ == "__main__":
    main()
