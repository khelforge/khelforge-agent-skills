import unittest

from scripts.security_check import check_file


class SecurityPolicyTests(unittest.TestCase):
    def test_normal_skill(self):
        self.assertEqual(check_file("skills/demo/SKILL.md", "100644", b"Safe text"), [])

    def test_environment_file(self):
        self.assertIn("environment file", check_file(".env.local", "100644", b""))

    def test_executable(self):
        self.assertTrue(check_file("scripts/demo.py", "100755", b""))

    def test_skill_attachment(self):
        self.assertIn("unexpected skill attachment", check_file("skills/demo/run.sh", "100644", b""))

    def test_private_key(self):
        data = b"-----BEGIN " + b"PRIVATE KEY-----"
        self.assertIn("private key", check_file("example.md", "100644", data))

    def test_token(self):
        data = b"gh" + b"p_" + b"A" * 36
        self.assertIn("GitHub token", check_file("example.md", "100644", data))

    def test_binary(self):
        self.assertIn("binary content", check_file("example.md", "100644", bytes([0])))
