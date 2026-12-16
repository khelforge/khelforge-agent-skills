import tempfile
import unittest
from pathlib import Path
from scripts.validate import ROOT, validate_skill


class ValidateTests(unittest.TestCase):
    def check(self, content):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "example" / "SKILL.md"
            path.parent.mkdir()
            path.write_text(content, encoding="utf-8")
            return validate_skill(path)

    def test_collection(self):
        paths = list((ROOT / "skills").glob("*/SKILL.md"))
        self.assertTrue(paths)
        for path in paths:
            with self.subTest(path=path):
                self.assertEqual(validate_skill(path), [])

    def test_valid(self):
        self.assertEqual(self.check("---\nname: example\ndescription: Use for examples\nlicense: MIT\n---\nInstructions\n"), [])

    def test_missing_frontmatter(self):
        self.assertTrue(self.check("Instructions"))

    def test_wrong_name(self):
        self.assertTrue(self.check("---\nname: different\ndescription: Example\nlicense: MIT\n---\nInstructions"))

    def test_duplicate_metadata(self):
        self.assertTrue(self.check("---\nname: example\nname: example\ndescription: Example\nlicense: MIT\n---\nInstructions"))

    def test_empty_body(self):
        self.assertTrue(self.check("---\nname: example\ndescription: Example\nlicense: MIT\n---\n"))

    def test_missing_description(self):
        self.assertTrue(self.check("---\nname: example\nlicense: MIT\n---\nInstructions"))
