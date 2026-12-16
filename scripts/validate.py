from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")


def validate_skill(path: Path) -> list[str]:
    errors = []
    if path.is_symlink() or path.parent.is_symlink():
        return ["symlinks are not supported"]
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0] != "---" or "---" not in lines[1:]:
        return ["missing frontmatter"]
    end = lines.index("---", 1)
    metadata = {}
    for line in lines[1:end]:
        key, sep, value = line.partition(": ")
        if not sep or key not in {"name", "description", "license"} or key in metadata:
            errors.append(f"invalid or duplicate metadata: {line}")
        else:
            metadata[key] = value.strip()
    name = metadata.get("name", "")
    if not NAME.fullmatch(name) or len(name) > 64 or name != path.parent.name:
        errors.append("invalid name or directory mismatch")
    if not 1 <= len(metadata.get("description", "")) <= 1024:
        errors.append("description must contain 1–1024 characters")
    if metadata.get("license") != "MIT":
        errors.append("expected MIT license")
    if not any(line.strip() for line in lines[end + 1:]):
        errors.append("missing skill instructions")
    return errors


def main() -> int:
    dirs = sorted(p for p in (ROOT / "skills").iterdir() if p.is_dir())
    if not dirs:
        print("No skills found", file=sys.stderr)
        return 1
    failed = False
    for directory in dirs:
        try:
            errors = validate_skill(directory / "SKILL.md")
        except (OSError, UnicodeError) as exc:
            errors = [str(exc)]
        for error in errors:
            print(f"{directory.name}: {error}", file=sys.stderr)
        if errors:
            failed = True
        else:
            print(f"PASS {directory.name}")
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
