import csv
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from scripts.check_cast import HEADER, compare, read_cast

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "check_cast.py"
FIRST = "a,lead,child,child.v2,rig.small,blue,dry"
SECOND = "b,lead,adult,adult.v1,rig.large,red,wet"


class CastTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.plan = Path(tmp.name) / "plan.csv"
        self.inventory = Path(tmp.name) / "observed.csv"
        self.write(self.plan, FIRST, SECOND)

    def write(self, path, *rows):
        path.write_text(
            "\n".join([",".join(HEADER), *rows]) + "\n", encoding="utf-8-sig"
        )

    def run_check(self, observed):
        return subprocess.run(
            [sys.executable, str(SCRIPT), str(self.plan), str(observed)],
            capture_output=True,
            text=True,
            check=False,
        )

    def test_reordered_inventory(self):
        self.write(self.inventory, SECOND, FIRST)
        result = self.run_check(self.inventory)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Visual review remains open", result.stdout)

    def test_wrong_age_revision_costume_and_state(self):
        self.write(self.inventory, FIRST, "b,lead,teen,teen.v1,rig.other,blue,dry")
        result = self.run_check(self.inventory)
        self.assertEqual(result.returncode, 1)
        for field in HEADER[2:]:
            self.assertIn(field + " mismatch", result.stderr)

    def test_missing_and_extra(self):
        self.write(self.inventory, SECOND, FIRST.replace("lead", "double"))
        self.assertEqual(
            list(compare(read_cast(self.plan), read_cast(self.inventory))),
            ["a / double: unplanned role", "a / lead: missing role"],
        )

    def test_malformed_or_ambiguous(self):
        for rows in [
            [],
            [FIRST, FIRST],
            [FIRST, SECOND.replace("adult.v1", "child.v2")],
            [FIRST.replace("blue", "")],
            [FIRST + ",extra"],
            [FIRST.replace("dry", " dry")],
            ['"truncated'],
        ]:
            with self.subTest(rows=rows), self.assertRaises((ValueError, csv.Error)):
                self.write(self.inventory, *rows)
                read_cast(self.inventory)

    def test_missing_file_bad_header_and_self_comparison(self):
        self.assertEqual(self.run_check(self.inventory).returncode, 2)
        self.inventory.write_text("wrong header\n", encoding="utf-8")
        self.assertEqual(self.run_check(self.inventory).returncode, 2)
        self.assertEqual(self.run_check(self.plan).returncode, 2)
