"""Ensure readers can find and copy each published workflow independently."""

from pathlib import Path
import re
import shutil
import tempfile
import unittest

from scripts.validate import ROOT, validate_skill


def table(path, header):
    lines = path.read_text(encoding="utf-8").splitlines()
    if lines.count(header) != 1:
        raise ValueError(f"Expected one catalog in {path.name}")
    start = lines.index(header) + 2
    width = header.count("|") - 1
    result = {}
    for line in lines[start:]:
        if not line.startswith("|"):
            break
        cells = [s.strip() for s in line.strip("|").split("|")]
        if len(cells) != width or not all(cells):
            raise ValueError(f"Missing table entry in {path.name}")
        key = cells[0]
        if key in result:
            raise ValueError(f"Duplicate {key} in {path.name}")
        result[key] = cells[1:]
    return result


class CatalogTests(unittest.TestCase):
    def setUp(self):
        self.paths = {p.name: p for p in (ROOT / "skills").iterdir() if p.is_dir()}

    def test_index_links(self):
        entries = table(ROOT / "README.md", "| Skill | Use case |")
        self.assertEqual(
            set(entries), {f"[{name}](skills/{name}/SKILL.md)" for name in self.paths}
        )

    def test_each_workflow_has_a_distinct_exercise(self):
        entries = table(
            ROOT / "docs" / "examples.md",
            "| Skill | Example request | Expected evidence |",
        )
        self.assertEqual(set(entries), set(self.paths))
        prompts = [prompt for prompt, _ in entries.values()]
        self.assertEqual(len(prompts), len(set(prompts)))

    def test_local_guides_resolve(self):
        for doc in ("README.md", "docs/installation.md", "docs/examples.md"):
            path = ROOT / doc
            for link in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
                if link.startswith(("https://", "http://", "#")):
                    continue
                with self.subTest(doc=doc, link=link):
                    item = (path.parent / link.split("#")[0]).resolve()
                    self.assertTrue(item.is_relative_to(ROOT))
                    self.assertTrue(item.exists())

    def test_standalone_project_copies(self):
        with tempfile.TemporaryDirectory() as tmp:
            for client in (".agents", ".claude"):
                for name, source in self.paths.items():
                    with self.subTest(client=client, skill=name):
                        files = {source / "SKILL.md", *source.glob("references/*.md")}
                        self.assertEqual(
                            {p for p in source.rglob("*") if p.is_file()}, files
                        )
                        dest = Path(tmp) / client / "skills" / name
                        self.assertEqual(validate_skill(source / "SKILL.md"), [])
                        shutil.copytree(source, dest)
                        for path in files:
                            self.assertEqual(
                                (dest / path.relative_to(source)).read_bytes(),
                                path.read_bytes(),
                            )
                        self.assertEqual(validate_skill(dest / "SKILL.md"), [])
