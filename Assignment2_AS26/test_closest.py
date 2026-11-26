"""
CSF302 Assignment 2 - Part B
Student: Wangchuk Gyeltshen (02240370)
Tests for closest.py. Run with:  python -m unittest test_closest -v
"""

import math
import random
import unittest

from closest import closest_pair, closest_pair_brute


def _dist(p_370, q_370):
    return math.hypot(p_370[0] - q_370[0], p_370[1] - q_370[1])


class TestClosestPair(unittest.TestCase):

    def check_result(self, points_370, result_370):
        """A result must be (d, i, j) with i < j and d = dist(points[i], points[j])."""
        d_370, i_370, j_370 = result_370
        self.assertLess(i_370, j_370)
        self.assertTrue(0 <= i_370 < len(points_370))
        self.assertTrue(0 <= j_370 < len(points_370))
        self.assertTrue(math.isclose(d_370, _dist(points_370[i_370], points_370[j_370]),
                                     abs_tol=1e-9))

    def compare(self, points_370):
        """Divide and conquer must give the same distance as brute force."""
        brute_370 = closest_pair_brute(points_370)
        dc_370 = closest_pair(points_370)
        self.check_result(points_370, dc_370)
        self.assertTrue(math.isclose(dc_370[0], brute_370[0], abs_tol=1e-9),
                        msg=f"points={points_370} brute={brute_370} dc={dc_370}")
        return dc_370

    # ---- example from the handout ----
    def test_handout_example(self):
        points_370 = [(2, 3), (12, 30), (40, 50), (5, 1), (12, 10), (3, 4)]
        d_370, i_370, j_370 = closest_pair(points_370)
        self.assertAlmostEqual(d_370, math.sqrt(2))
        self.assertEqual((i_370, j_370), (0, 5))

    # ---- 500+ random inputs of 2 to 50 points ----
    def test_random_integer_points(self):
        rng_370 = random.Random(370)
        for _ in range(500):
            n_370 = rng_370.randint(2, 50)
            # small grid, so duplicates and equal distances happen often
            points_370 = [(rng_370.randint(0, 30), rng_370.randint(0, 30))
                          for _ in range(n_370)]
            self.compare(points_370)

    def test_random_float_points(self):
        rng_370 = random.Random(2240370)
        for _ in range(500):
            n_370 = rng_370.randint(2, 50)
            points_370 = [(rng_370.uniform(-1000, 1000), rng_370.uniform(-1000, 1000))
                          for _ in range(n_370)]
            self.compare(points_370)

    # ---- edge cases ----
    def test_exactly_two_points(self):
        points_370 = [(1, 1), (4, 5)]
        self.assertEqual(closest_pair(points_370), (5.0, 0, 1))
        self.assertEqual(closest_pair_brute(points_370), (5.0, 0, 1))

    def test_duplicate_points(self):
        points_370 = [(7, 7), (1, 2), (9, 4), (1, 2), (3, 8)]
        d_370, i_370, j_370 = self.compare(points_370)
        self.assertEqual(d_370, 0)
        self.assertEqual((i_370, j_370), (1, 3))

    def test_all_points_duplicate(self):
        points_370 = [(5, 5)] * 10
        d_370, _, _ = self.compare(points_370)
        self.assertEqual(d_370, 0)

    def test_vertical_line(self):
        # every point has x = 4, so splitting by x value alone would fail
        points_370 = [(4, y) for y in (0, 10, 25, 31, 50, 62, 80, 99)]
        d_370, i_370, j_370 = self.compare(points_370)
        self.assertEqual(d_370, 6)
        self.assertEqual((i_370, j_370), (2, 3))

    def test_vertical_line_random(self):
        rng_370 = random.Random(37)
        for _ in range(100):
            n_370 = rng_370.randint(2, 50)
            points_370 = [(3, rng_370.randint(0, 500)) for _ in range(n_370)]
            self.compare(points_370)

    def test_pair_across_dividing_line(self):
        # 8 points sorted by x: the split is after (29, 5), so (29, 5) is the
        # last point on the left and (31, 5) is the first point on the right.
        # Best inside each half is about 10, but the true answer is 2, across the line.
        points_370 = [(0, 0), (10, 0), (20, 0), (29, 5),
                      (31, 5), (40, 0), (50, 0), (60, 0)]
        left_370 = closest_pair_brute(points_370[:4])
        right_370 = closest_pair_brute(points_370[4:])
        self.assertGreater(left_370[0], 2)
        self.assertGreater(right_370[0], 2)
        d_370, i_370, j_370 = self.compare(points_370)
        self.assertEqual(d_370, 2)
        self.assertEqual((i_370, j_370), (3, 4))

    def test_pair_across_dividing_line_shuffled(self):
        # same points in a different order: indices must still be correct
        points_370 = [(60, 0), (31, 5), (0, 0), (40, 0),
                      (10, 0), (29, 5), (50, 0), (20, 0)]
        d_370, i_370, j_370 = self.compare(points_370)
        self.assertEqual(d_370, 2)
        self.assertEqual((i_370, j_370), (1, 5))

    def test_too_few_points(self):
        with self.assertRaises(ValueError):
            closest_pair([(1, 1)])
        with self.assertRaises(ValueError):
            closest_pair_brute([])


if __name__ == "__main__":
    unittest.main(verbosity=2)
