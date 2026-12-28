import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from scripts.check_production_plan import compare_edit, dialogue, timeline

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "check_production_plan.py"
CAMERA = """## Camera
| `01_010` | 00:00–00:02 | 0–48 | 35 | Open window |
| `01_020` | 00:02–00:03 | 48–72 | 50 | Close window |
"""
MASTER = (
    CAMERA
    + """### Credits
| 00:03–00:04 | Credits |
"""
)
DIRECTOR = (
    CAMERA
    + """### Motion 01
| `01_010` | 00:00–00:02 | Opening | Push |
| `01_020` | 00:02–00:03 | Closing | Pull |
### Sound 01
| `01_010` | 00:00–00:02 | Room | Wind |
| `01_020` | 00:02–00:03 | Room | Latch |
### Read 01
| `01.A` Friend | Come in. | Entra. | Whisper |
"""
)
LEDGER = """Token_ID,Scene,Cue,Language,Role,Ordinal,Script_token,Kind,Take_ID,Sample_rate_Hz,Sample_in,Sample_out_exclusive
A,S01,T01.A,en,Friend,1,Come,Word,,,,
B,S01,T01.A,en,Friend,2,in.,Word,,,,
C,S01,T01.A,es,Friend,1,Entra.,Word,,,,
"""
EDIT = """edit_id,plan_id,in_frame,out_frame
a,01_010,0,21
b,01_010,21,48
c,01_020,48,72
d,CREDITS,72,96
"""


class ProductionTests(unittest.TestCase):
    def setUp(self):
        root = tempfile.TemporaryDirectory()
        self.addCleanup(root.cleanup)
        self.master, self.director, self.ledger, self.edit = [
            Path(root.name) / n
            for n in ("main.md", "direction.md", "dialogue.csv", "cut.csv")
        ]
        for path, data in zip(
            (self.master, self.director, self.ledger, self.edit),
            (MASTER, DIRECTOR, LEDGER, EDIT),
        ):
            path.write_text(data, encoding="utf-8-sig")
        self.cuts, self.cues, _ = timeline(self.master, self.director, 24, 96)

    def test_document_only(self):
        cmd = [
            sys.executable,
            str(SCRIPT),
            "--master",
            str(self.master),
            "--director",
            str(self.director),
            "--ledger",
            str(self.ledger),
            "--fps",
            "24",
            "--frames",
            "96",
            "--languages",
            "en",
            "es",
        ]
        data = json.loads(subprocess.check_output(cmd))
        self.assertEqual(data["edit"], {"status": "unverified"})
        self.assertEqual(data["media"], "not inspected")
        self.assertEqual(data["untimed_tokens"], 3)
        self.assertEqual(data["credit_frames"], 24)
        self.assertNotIn("Entra", str(data))
        strict = subprocess.run([*cmd, "--require-timings"], capture_output=True)
        self.assertEqual(strict.returncode, 1)
        self.assertIn(b"Take timing", strict.stderr)

    def test_split_and_credit(self):
        result = compare_edit(self.edit, self.cuts)
        self.assertEqual(
            (result["edit_units"], result["split_story_shots"], result["credit_units"]),
            (4, 1, 1),
        )

    def test_invalid_edits(self):
        for bad in [
            EDIT.replace("21,48", "20,48"),
            EDIT.replace("21,48", "22,48"),
            EDIT.replace("b,", "a,"),
            EDIT.replace("21,48", "21,49"),
            EDIT.split("d,")[0],
            EDIT.replace("CREDITS", "01_020"),
        ]:
            self.edit.write_text(bad)
            with self.assertRaises(ValueError):
                compare_edit(self.edit, self.cuts)

    def test_timeline_faults(self):
        for bad in [
            DIRECTOR.replace("00:02 | Room", "00:01 | Room"),
            DIRECTOR.replace("35 |", "40 |"),
            DIRECTOR.replace("00:03 | Closing", "00:04 | Closing"),
            DIRECTOR + CAMERA,
            DIRECTOR.replace(
                "`01_010` | 00:00–00:02 | Opening", "ignored | 00:00–00:02 | Opening"
            ),
        ]:
            self.director.write_text(bad)
            with self.assertRaises(ValueError):
                timeline(self.master, self.director, 24, 96)

    def test_matching_but_broken_plans(self):
        for old, new in [
            ("00:02–00:03", "00:01–00:03"),
            ("0–48", "0–47"),
            ("00:03–00:04", "00:02–00:04"),
        ]:
            self.master.write_text(MASTER.replace(old, new))
            self.director.write_text(DIRECTOR.replace(old, new))
            with self.assertRaises(ValueError):
                timeline(self.master, self.director, 24, 96)

    def test_missing_or_changed_performance(self):
        for bad in [
            LEDGER.split("C,")[0],
            LEDGER.replace("Entra.", "Ven."),
            LEDGER.replace("B,S", "A,S"),
            LEDGER.replace("Friend,2", "Friend,3"),
            LEDGER.replace("Friend", "Visitor"),
            LEDGER.replace("Word,,,,", "Word,t,,,"),
        ]:
            self.ledger.write_text(bad)
            with self.assertRaises(ValueError):
                dialogue(self.ledger, self.cues, ["en", "es"], False)

    def test_take_boundaries(self):
        data = (
            LEDGER.replace(",,,,", ",one,48000,0,2", 1)
            .replace(",,,,", ",one,48000,2,4", 1)
            .replace(",,,,", ",dos,44100,0,9", 1)
        )
        self.ledger.write_text(data)
        self.assertEqual(
            dialogue(self.ledger, self.cues, ["en", "es"], True)["timed_tokens"], 3
        )
        for bad in ["48000,1,4", "48000,2,2", "44100,2,4"]:
            self.ledger.write_text(data.replace("48000,2,4", bad))
            with self.assertRaises(ValueError):
                dialogue(self.ledger, self.cues, ["en", "es"], True)
