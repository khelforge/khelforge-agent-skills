import unittest

from scripts.security_check import check_file


class SecurityPolicyTests(unittest.TestCase):
    def test_normal_skill(self):
        self.assertEqual(check_file("skills/demo/SKILL.md", "100644", b"Safe text"), [])

    def test_skill_reference(self):
        path = "skills/demo/references/guide.md"
        self.assertEqual(check_file(path, "100644", b"Safe text"), [])
        self.assertTrue(check_file(path, "100755", b"Safe text"))

    def test_environment_file(self):
        self.assertIn("environment file", check_file(".env.local", "100644", b""))

    def test_executable(self):
        self.assertTrue(check_file("scripts/demo.py", "100755", b""))

    def test_skill_attachment(self):
        for path in (
            "skills/demo/run.sh",
            "skills/demo/guide.md",
            "skills/demo/assets/guide.md",
            "skills/demo/references/run.sh",
            "skills/demo/references/guide.md.sh",
            "skills/demo/references/data.json",
            "skills/demo/references/.hidden.md",
            "skills/demo/references/SKILL.md",
            "skills/demo/references/nested/guide.md",
            "skills/demo/skills/other/references/guide.md",
        ):
            with self.subTest(path=path):
                self.assertIn("unexpected skill attachment", check_file(path, "100644", b""))

    def test_private_key(self):
        data = b"-----BEGIN " + b"PRIVATE KEY-----"
        self.assertIn("private key", check_file("example.md", "100644", data))

    def test_token(self):
        data = b"gh" + b"p_" + b"A" * 36
        self.assertIn("GitHub token", check_file("example.md", "100644", data))

    def test_binary(self):
        self.assertIn("binary content", check_file("example.md", "100644", bytes([0])))
