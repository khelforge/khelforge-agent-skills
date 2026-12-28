"""Compare bilingual film documents and an optional independent edit list. Read only."""

import argparse
from collections import Counter, defaultdict
import csv
import json
from pathlib import Path
import re

SHOT = re.compile(r"`(\d{2,}_\d{3,})`")
CUE = re.compile(r"`(\d{2,}\.(?:\d+|[A-Z]+))` (.+)")
TOKEN_FIELDS = (
    "Token_ID",
    "Scene",
    "Cue",
    "Language",
    "Role",
    "Ordinal",
    "Script_token",
    "Kind",
)
TIMING = ("Take_ID", "Sample_rate_Hz", "Sample_in", "Sample_out_exclusive")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def number(value, where):
    require(value.isascii() and value.isdigit(), f"{where} expected unsigned integer")
    return int(value)


def span(value, fps, where):
    m = re.fullmatch(r"(\d+):([0-5]\d)\s*[–-]\s*(\d+):([0-5]\d)", value)
    require(m, f"{where} invalid time range")
    a, b, c, d = map(int, m.groups())
    return ((60 * a + b) * fps, (60 * c + d) * fps)


def rows(path, fields):
    with path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f, strict=True)
        names = reader.fieldnames or []
        require(
            set(fields) <= set(names) and len(names) == len(set(names)),
            "Missing or duplicate CSV header",
        )
        for row in reader:
            where = f"CSV row {reader.line_num}"
            require(
                None not in row
                and None not in row.values()
                and all(row[k].strip() for k in fields),
                f"{where} incomplete",
            )
            yield where, row


def read_book(path):
    section = ""
    cameras = {}
    directions = {"motion": {}, "sound": {}}
    credits = []
    cues = {}
    for ln, line in enumerate(path.read_text(encoding="utf-8-sig").splitlines(), 1):
        if line.startswith("#"):
            section = line.lstrip("# ").strip().lower()
        if not (line.startswith("|") and line.endswith("|")):
            continue
        row = [x.strip() for x in line[1:-1].split("|")]
        first = row[0]
        where = f"Book line {ln}"
        shot = SHOT.fullmatch(first)
        cue = CUE.fullmatch(first)
        if shot:
            name = shot[1]
            kind = section.split(" ", 1)[0]
            if kind in directions:
                dst = directions[kind]
                width = 4
            else:
                dst = cameras
                width = 5
            require(len(row) == width and all(row), f"{where} incomplete shot")
            require(name not in dst, f"{where} duplicate shot")
            dst[name] = row[1:]
        elif cue:
            require(
                len(row) == 4 and all(row) and cue[1] not in cues,
                f"{where} duplicate or incomplete cue",
            )
            cues[cue[1]] = (cue[2], row[1], row[2])
        elif section == "credits" and re.match(r"\d", first):
            require(len(row) == 2 and row[1], f"{where} incomplete credit")
            credits.append(first)
    return cameras, directions, credits, cues


def timeline(master, director, fps, frames):
    require(fps > 0 and frames > 0, "Expected a positive whole rate and frame count")
    primary, _, credits, _ = read_book(master)
    copy, directions, _, cues = read_book(director)
    require(primary and list(primary) == list(copy), "Camera IDs or order disagree")
    for kind, table in directions.items():
        require(table.keys() == primary.keys(), f"{kind} coverage differs from cameras")
    end = 0
    cuts = {}
    for shot, data in primary.items():
        require(data == copy[shot], f"{shot} camera plans disagree")
        interval, indices, _, _ = data
        start, stop = span(interval, fps, shot)
        require(start == end and stop > start, f"{shot} story gap or overlap")
        require(
            re.fullmatch(rf"{start}\s*[–-]\s*{stop}", indices),
            f"{shot} incorrect frame bounds",
        )
        for kind, table in directions.items():
            require(
                span(table[shot][0], fps, shot) == (start, stop),
                f"{shot} {kind} timing differs",
            )
        cuts[shot] = (start, stop)
        end = stop
    story = end
    for time in credits:
        start, stop = span(time, fps, "Credits")
        require(start == end and stop > start, "Credit gap or overlap")
        end = stop
    require(end == frames, "Total duration differs from delivery")
    require(
        cues
        and all(key.split(".")[0] in {s.split("_")[0] for s in cuts} for key in cues),
        "Missing cues or unknown scene",
    )
    if credits:
        cuts["CREDITS"] = (story, end)
    return (
        cuts,
        cues,
        {
            "story_shots": len(primary),
            "story_frames": story,
            "credit_ranges": len(credits),
            "credit_frames": end - story,
            "total_frames": end,
        },
    )


def dialogue(path, cues, languages, strict):
    require(
        len(languages) == 2 and len(set(languages)) == 2,
        "Expected two different languages",
    )
    tokens = defaultdict(list)
    ids = set()
    counts = {lang: Counter() for lang in languages}
    previous = {}
    timed = 0
    for where, row in rows(path, TOKEN_FIELDS):
        lang = row["Language"]
        token_id = row["Token_ID"]
        cue = row["Cue"].removeprefix("T")
        key = (lang, cue)
        require(cue in cues and lang in languages, f"{where} unknown cue or language")
        require(token_id not in ids, f"{where} repeated token")
        ids.add(token_id)
        require(
            row["Scene"].removeprefix("S") == cue.split(".")[0]
            and row["Role"] == cues[cue][0],
            f"{where} scene or actor mismatch",
        )
        require(
            number(row["Ordinal"], where) == len(tokens[key]) + 1,
            f"{where} token order",
        )
        kind = row["Kind"]
        require(kind in ("Word", "Pause"), f"{where} unknown token kind")
        counts[lang][kind] += 1
        tokens[key].append(row["Script_token"])
        timing = [row.get(k, "").strip() for k in TIMING]
        if any(timing):
            require(all(timing), f"{where} incomplete take timing")
            take, rate, a, b = timing
            hz, start, stop = (number(x, where) for x in (rate, a, b))
            require(hz > 0 and stop > start, f"{where} invalid sample range")
            k = (lang, take)
            old_rate, old_end = previous.get(k, (hz, 0))
            require(
                hz == old_rate and start >= old_end, f"{where} take rate or overlap"
            )
            previous[k] = (hz, stop)
            timed += 1
    for cue, parts in cues.items():
        for language, phrase in zip(languages, parts[1:]):
            seq = tokens[language, cue]
            require(
                seq and " ".join(seq).split() == phrase.split(),
                f"{cue} {language} missing or changed dialogue",
            )
    require(not strict or timed == len(ids), "Take timing required for every token")
    return {
        "cue_pairs": len(cues),
        "tokens": counts,
        "timed_tokens": timed,
        "untimed_tokens": len(ids) - timed,
    }


def compare_edit(path, cuts):
    if path is None:
        return {"status": "unverified"}
    names = set()
    pieces = Counter()
    end = 0
    expected = iter(cuts.items())
    current = next(expected)
    for where, row in rows(path, ("edit_id", "plan_id", "in_frame", "out_frame")):
        unit = row["edit_id"]
        target = row["plan_id"]
        require(
            current and target == current[0] and unit not in names,
            f"{where} unexpected edit unit",
        )
        start = number(row["in_frame"], where)
        stop = number(row["out_frame"], where)
        limit = current[1][1]
        require(
            start == end and start < stop <= limit,
            f"{where} edit gap, overlap or crossed cut",
        )
        names.add(unit)
        pieces[target] += 1
        end = stop
        if stop == limit:
            current = next(expected, None)
    require(current is None, "Incomplete edit list")
    return {
        "status": "ranges matched",
        "edit_units": len(names),
        "split_story_shots": sum(k != "CREDITS" and v > 1 for k, v in pieces.items()),
        "credit_units": pieces["CREDITS"],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("master", "director", "ledger"):
        parser.add_argument("--" + name, type=Path, required=True)
    parser.add_argument("--edit", type=Path)
    parser.add_argument("--fps", type=int, required=True)
    parser.add_argument("--frames", type=int, required=True)
    parser.add_argument("--languages", nargs=2, required=True)
    parser.add_argument("--require-timings", action="store_true")
    args = parser.parse_args()
    try:
        require(not args.master.samefile(args.director), "Supply two independent books")
        cuts, cues, summary = timeline(
            args.master, args.director, args.fps, args.frames
        )
        summary.update(
            dialogue(args.ledger, cues, args.languages, args.require_timings)
        )
        summary["edit"] = compare_edit(args.edit, cuts)
        summary["media"] = "not inspected"
        print(json.dumps(summary, sort_keys=True))
    except (OSError, ValueError, csv.Error) as e:
        parser.exit(1, f"Plan check failed. {e}\n")


if __name__ == "__main__":
    main()
