import contextlib
import io
import unittest

from scripts.blender_contact import classify, parse_args


class ContactTests(unittest.TestCase):
    def test_one_inside_vertex_requires_review(self):
        self.assertEqual(
            classify({4: 2.0, 5: 0.1, 6: -0.6}, 1.0, 0.5),
            ("possible_penetration", 6, -0.6),
        )

    def test_nearest_point_of_lifted_patch(self):
        self.assertEqual(classify({2: 2.0, 3: 1.5}, 1.0, 0.5), ("possible_gap", 3, 1.5))

    def test_inclusive_asymmetric_tolerances(self):
        for value in (-0.5, 0.0, 1.0):
            with self.subTest(value=value):
                self.assertEqual(
                    classify({1: 3.0, 2: value}, 1.0, 0.5), ("within_limits", 2, value)
                )

    def test_invalid_sampling_parameters(self):
        argv = (
            "--source hand --group finger --target prop --start 3 --stop 5 "
            "--gap-mm 1 --penetration-mm 0.5"
        ).split()
        self.assertEqual(parse_args(argv).substeps, 1)
        for change in (
            "--stop 3",
            "--start 6",
            "--target hand",
            "--substeps 0",
            "--gap-mm nan",
            "--penetration-mm inf",
            "--gap-mm -1",
        ):
            with self.subTest(change=change), contextlib.redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit):
                    parse_args(argv + change.split())
