"""Compare an approved cast breakdown with an independent scene inventory."""

import argparse
import csv
import sys
from pathlib import Path

HEADER = ("shot", "role", "age", "model", "rig", "wardrobe", "state")
FIELDS = HEADER[2:]


def read_cast(path):
    rows = {}
    ages = {}
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.reader(stream, strict=True)
        if tuple(next(reader, [])) != HEADER:
            raise ValueError(f"{path.name}: expected {','.join(HEADER)}")
        for row in reader:
            location = f"{path.name} row {reader.line_num}"
            if len(row) != len(HEADER) or any(
                not v.strip() or v != v.strip() for v in row
            ):
                raise ValueError(f"{location}: blank, padded or missing field")
            shot, role, age, model, *_ = row
            if (shot, role) in rows:
                raise ValueError(f"{location}: repeated shot and role")
            if ages.setdefault((role, model), age) != age:
                raise ValueError(f"{location}: model revision reused across age stages")
            rows[shot, role] = tuple(row[2:])
    if not rows:
        raise ValueError(f"{path.name}: empty inventory")
    return rows


def compare(expected, observed):
    for key in sorted(expected.keys() | observed.keys()):
        label = " / ".join(key)
        if key not in expected:
            yield f"{label}: unplanned role"
        elif key not in observed:
            yield f"{label}: missing role"
        else:
            for field, target, actual in zip(FIELDS, expected[key], observed[key]):
                if target != actual:
                    yield f"{label}: {field} mismatch"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("breakdown", type=Path)
    parser.add_argument("inventory", type=Path)
    args = parser.parse_args()
    try:
        if args.breakdown.samefile(args.inventory):
            raise ValueError("Use a separate observed inventory")
        plan = read_cast(args.breakdown)
        issues = list(compare(plan, read_cast(args.inventory)))
    except (OSError, ValueError, csv.Error) as exc:
        print(f"Invalid input: {exc}", file=sys.stderr)
        return 2
    if issues:
        print("\n".join(issues), file=sys.stderr)
        return 1
    print(f"Matched {len(plan)} shot and role records. Visual review remains open.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
