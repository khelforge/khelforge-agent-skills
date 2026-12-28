import json
import subprocess
import sys
import tempfile
import unittest
import wave
from pathlib import Path

from scripts.check_sound import inspect_plan, unique_keys

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "check_sound.py"


class SoundTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.plan = {
            "fps": "24",
            "sample_rate": 48000,
            "frames": 24,
            "quiet_db": -60,
            "gap_frames": 3,
            "regions": [
                [0, 10, "bed"],
                [10, 12, "silence"],
                [12, 14, "quiet"],
                [14, 24, "bed"],
            ],
            "versions": {"en": {"mix": "mix.wav", "bed": "bed.wav"}},
        }
        self.make()

    def write(self, name, raw, width):
        with wave.open(str(self.root / name), "wb") as f:
            f.setparams((2, width, 48000, 0, "NONE", ""))
            f.writeframes(raw)

    def make(self, width=2, gap=None, leak=False, offsets=(0, 0), prefix=""):
        loud = (1 << (8 * width - 2)).to_bytes(width, "little", signed=True)
        tone = (1 << (8 * width - 6)).to_bytes(width, "little", signed=True)
        bed = bytearray(tone * 96000)
        mix = bytearray(tone * 96000)

        def put(buf, sample, channel, value):
            start = (sample * 2 + channel) * width
            buf[start : start + width] = value

        mix[40000 * width : 48000 * width] = bytes(8000 * width)
        if leak:
            put(mix, 23999, 1, (1).to_bytes(width, "little"))
        if gap:
            for i in range(*gap):
                put(bed, i, 1, (-1).to_bytes(width, "little", signed=True))
        for frame, shift in zip((3, 20), offsets):
            if shift is not None:
                put(mix, 2000 * frame + shift, 0, loud)
        self.write(prefix + "mix.wav", mix, width)
        self.write(prefix + "bed.wav", bed, width)

    def inspect(self):
        return inspect_plan(self.plan, self.root)["versions"]["en"]

    def anchors(self):
        self.plan.update(
            anchors=[[2, 3, 4], [19, 20, 21]], tolerance_samples=4, onset_db=-12
        )

    def test_missing_bed_under_nonzero_mix_and_one_sample_leak(self):
        for width in (2, 3, 4):
            with self.subTest(width=width):
                self.make(width, gap=(4000, 10000), leak=True)
                self.assertEqual(
                    self.inspect()["findings"],
                    [
                        dict(issue="low_background", channel=1, frame=2, stop=5),
                        dict(issue="silence_leak", frame=11, sample=23999, channel=1),
                    ],
                )

    def test_short_dips_and_directed_quiet_are_excluded(self):
        self.make(gap=(16000, 32000))
        self.assertEqual(self.inspect()["findings"], [])

    def test_gap_to_last_sample(self):
        self.make(gap=(40000, 48000))
        self.assertEqual(
            self.inspect()["findings"],
            [dict(issue="low_background", channel=1, frame=20, stop=24)],
        )

    def test_isolate_shift_in_one_dub(self):
        self.anchors()
        self.make(width=3, offsets=(-4, 42), prefix="dub")
        self.plan["versions"]["hi"] = dict(mix="dubmix.wav", bed="dubbed.wav")
        rows = inspect_plan(self.plan, self.root)["versions"]
        self.assertEqual(rows["en"]["findings"], [])
        self.assertEqual(rows["hi"]["last_minus_first_offset_samples"], 46)
        self.assertEqual(
            rows["hi"]["findings"],
            [dict(issue="onset_offset", frame=20, offset_samples=42)],
        )

    def test_missing_timing_anchor(self):
        self.anchors()
        self.make(offsets=(None, 0))
        row = self.inspect()
        self.assertEqual(row["findings"], [dict(issue="missing_onset", frame=3)])
        self.assertIsNone(row["last_minus_first_offset_samples"])

    def test_missing_reviews_are_not_counted(self):
        self.plan["regions"] = [[0, 24, "quiet"]]
        row = inspect_plan(self.plan, self.root)
        for kind in ("silence_checked", "timing_checked", "background_checked"):
            self.assertFalse(row[kind])

    def test_invalid_maps(self):
        for field, value in [
            ("gap_frames", 0),
            ("quiet_db", float("nan")),
            ("fps", "0"),
            ("regions", [[0, 14, "bed"], [15, 24, "quiet"]]),
            ("regions", [[0, 15, "bed"], [14, 24, "silence"]]),
            ("regions", [[0, 13, "mute"]]),
            ("regions", [[0, 12, "quiet"]]),
            ("versions", {}),
            ("versions", {"en": {"mix": "mix.wav", "bed": "mix.wav"}}),
            ("sample_rate", 44100),
        ]:
            with self.subTest(field=field, value=value), self.assertRaises(ValueError):
                inspect_plan({**self.plan, field: value}, self.root)
        with self.assertRaises(ValueError):
            json.loads('{"en": 1, "en": 2}', object_pairs_hook=unique_keys)

    def test_rational_frame_rate(self):
        self.plan.update(fps="30000/1001", frames=30, regions=[[0, 30, "quiet"]])
        for name in ("bed.wav", "mix.wav"):
            self.write(name, bytes(48048 * 4), 2)
        self.assertEqual(self.inspect()["findings"], [])
        self.plan["regions"] = [[0, 1, "silence"], [1, 30, "quiet"]]
        with self.assertRaisesRegex(ValueError, "fractional silence"):
            self.inspect()

    def test_cli_status_and_truncation(self):
        plan = self.root / "edit.json"
        plan.write_text(json.dumps(self.plan), encoding="utf-8")

        def run(expected):
            result = subprocess.run(
                [sys.executable, str(SCRIPT), str(plan)], capture_output=True, text=True
            )
            self.assertEqual(result.returncode, expected, result.stderr)
            return result

        self.assertFalse(json.loads(run(0).stdout)["timing_checked"])
        self.make(leak=True)
        self.assertIn("silence_leak", run(1).stdout)
        path = self.root / "bed.wav"
        path.write_bytes(path.read_bytes()[:-4])
        self.assertEqual(run(2).stdout, "")
