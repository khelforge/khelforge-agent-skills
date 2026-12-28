from array import array
from fractions import Fraction
from io import BytesIO
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from scripts.check_export import check_audio, check_cadence, inspect, regions


def samples(*data):
    pcm = array("f", data)
    if sys.byteorder != "little":
        pcm.byteswap()
    return BytesIO(pcm.tobytes())


class ExportTests(unittest.TestCase):
    def test_fractional_clock(self):
        times = [{"best_effort_timestamp": v} for v in (0, 42, 83, 125)]
        check_cadence(times, 4, Fraction(24), Fraction(1, 1000))
        with self.assertRaisesRegex(ValueError, "count"):
            check_cadence(times, 5, Fraction(24), Fraction(1, 1000))
        for bad in (42, 85, 126):
            times[2]["best_effort_timestamp"] = bad
            with self.assertRaisesRegex(ValueError, "frame 2"):
                check_cadence(times, 4, Fraction(24), Fraction(1, 1000))

    def test_regions(self):
        for invalid in [
            [("1:4", "audible")],
            [("2:2", "silence")],
            [("0:2", "audible"), ("1:3", "silence")],
        ]:
            with self.assertRaises(ValueError):
                regions(invalid, 3)

    def test_fractional_samples(self):
        spans = regions([("1:2", "audible"), ("0:1", "silence")], 2)
        check_audio(samples(0, 0, 0, 0, 0.5, 0.5), 2, Fraction(3, 2), 2, spans)
        for values, error in [
            ((0, 0, 0, 0.000001, 0.5, 0.5), "silence"),
            ((0, 0, 0, 0, 0.5, 0), "channel 2"),
            ((0, 0, 0, 0, 0.5, float("nan")), "Invalid sample"),
            ((0, 0, 0, 0, 0.5), "Missing audio"),
        ]:
            with self.assertRaisesRegex(ValueError, error):
                check_audio(samples(*values), 2, Fraction(3, 2), 2, spans)

    @unittest.skipUnless(
        shutil.which("ffmpeg") and shutil.which("ffprobe"), "FFmpeg unavailable"
    )
    def test_local_export(self):
        with tempfile.TemporaryDirectory() as tmp:
            movie = Path(tmp) / "silent test.mov"
            subprocess.run(
                [
                    "ffmpeg",
                    "-v",
                    "error",
                    "-f",
                    "lavfi",
                    "-i",
                    "color=s=64x48:r=24:d=0.25",
                    "-f",
                    "lavfi",
                    "-i",
                    "anullsrc=r=48000:cl=stereo:d=0.25",
                    "-c:v",
                    "mpeg4",
                    "-c:a",
                    "pcm_s16le",
                    str(movie),
                ],
                check=True,
            )
            args = (movie, 6, Fraction(24), "64x48")
            self.assertEqual(inspect(*args, [(0, 6, "silence")])["channels"], 2)
            with self.assertRaisesRegex(ValueError, "Quiet"):
                inspect(*args, [(0, 1, "audible")])
            with self.assertRaisesRegex(ValueError, "Picture size"):
                inspect(movie, 6, Fraction(24), "128x96", [])
