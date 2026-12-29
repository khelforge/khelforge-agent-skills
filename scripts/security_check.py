"""Check the tracked snapshot against this repository's narrow security policy."""
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILL_FILE = re.compile(r"skills/[^/]+/(?:SKILL|references/[a-z0-9-]+)\.md")
RULES = {
    "private key": re.compile(rb"-----BEGIN (?:[A-Z0-9]+ )*PRIVATE KEY-----"),
    "GitHub token": re.compile(rb"(?:gh[pousr]_[A-Za-z0-9]{36,}|github_pat_[A-Za-z0-9_]{40,})"),
    "AWS access key": re.compile(rb"(?:AKIA|ASIA)[A-Z0-9]{16}"),
    "OpenAI-style token": re.compile(rb"sk-(?:proj-|svcacct-)?[A-Za-z0-9_-]{32,}"),
}


def check_file(relative: str, mode: str, data: bytes) -> list[str]:
    path = Path(relative)
    errors = []
    if mode != "100644":
        errors.append("non-regular or executable tracked file")
    if any(part == ".env" or part.startswith(".env.") for part in path.parts):
        errors.append("environment file")
    if path.suffix.lower() in {".pem", ".key", ".p12", ".pfx", ".kdbx"}:
        errors.append("potential credential file")
    if path.parts[0] == "skills" and not SKILL_FILE.fullmatch(relative):
        errors.append("unexpected skill attachment")
    if b"\x00" in data:
        errors.append("binary content")
    for label, pattern in RULES.items():
        if pattern.search(data):
            errors.append(label)
    return errors


def main() -> int:
    result = subprocess.run(
        ["git", "ls-files", "--stage", "-z"], cwd=ROOT, check=True, stdout=subprocess.PIPE
    )
    failed = False
    entries = result.stdout.split(b"\x00")
    for entry in filter(None, entries):
        metadata, raw_path = entry.split(b"\t", 1)
        mode, _, stage = metadata.decode("ascii").split()
        relative = raw_path.decode("utf-8")
        path = ROOT / relative
        if stage != "0" or mode != "100644" or path.is_symlink() or not path.is_file():
            print(f"FAIL {relative}: unexpected index or file type", file=sys.stderr)
            failed = True
            continue
        for error in check_file(relative, mode, path.read_bytes()):
            print(f"FAIL {relative}: {error}", file=sys.stderr)
            failed = True
    if not failed:
        print("PASS tracked-file security policy")
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
