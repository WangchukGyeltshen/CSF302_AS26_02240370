"""
CSF302 Assignment 3 - Part B
Student: Wangchuk Gyeltshen (02240370)
Tests for sorts.py. Run with:  python -m unittest test_sorts -v
sorted() is used here only to check the answers.
"""

import inspect
import random
import sys
import unittest

from sorts import quicksort_basic, quicksort_improved

CUTOFFS_370 = [1, 4, 8, 16, 32, 64]


class TestSorts(unittest.TestCase):

    def check_both(self, data_370):
        """Sort copies with both functions and compare with sorted()."""
        expected_370 = sorted(data_370)
        basic_370 = data_370[:]
        self.assertIsNone(quicksort_basic(basic_370))      # sorts in place
        self.assertEqual(basic_370, expected_370)
        for cutoff_370 in CUTOFFS_370:
            improved_370 = data_370[:]
            self.assertIsNone(quicksort_improved(improved_370, cutoff=cutoff_370))
            self.assertEqual(improved_370, expected_370, msg=f"cutoff={cutoff_370}")

    # ---- at least 500 random lists ----
    def test_random_lists(self):
        rng_370 = random.Random(370)
        for _ in range(500):
            n_370 = rng_370.randint(0, 200)
            data_370 = [rng_370.randint(-1000, 1000) for _ in range(n_370)]
            self.check_both(data_370)

    def test_random_lists_with_duplicates(self):
        rng_370 = random.Random(2240370)
        for _ in range(500):
            n_370 = rng_370.randint(0, 200)
            data_370 = [rng_370.choice([100, 500, 50, 1000]) for _ in range(n_370)]
            self.check_both(data_370)

    # ---- edge cases ----
    def test_empty_list(self):
        self.check_both([])

    def test_one_element(self):
        self.check_both([42])

    def test_two_elements(self):
        self.check_both([2, 1])
        self.check_both([1, 2])

    def test_all_equal(self):
        self.check_both([100] * 300)

    def test_already_sorted(self):
        self.check_both(list(range(300)))

    def test_reverse_sorted(self):
        self.check_both(list(range(300, 0, -1)))

    def test_negative_numbers(self):
        self.check_both([-5, 3, -1, 0, -100, 7, -5, 2, -3])
        self.check_both(list(range(-1, -301, -1)))

    def test_original_list_is_changed_in_place(self):
        data_370 = [3, 1, 2]
        same_object_370 = data_370
        quicksort_improved(data_370)
        self.assertIs(data_370, same_object_370)
        self.assertEqual(same_object_370, [1, 2, 3])

    # ---- the bank's real problem: large sorted and duplicate data ----
    def test_basic_crashes_on_large_sorted_input(self):
        # documents the bug: depth grows as n, so Python's limit is hit
        with self.assertRaises(RecursionError):
            quicksort_basic(list(range(5000)))

    def test_improved_on_large_sorted_and_duplicate_input(self):
        data_370 = list(range(100_000))
        quicksort_improved(data_370)
        self.assertEqual(data_370, list(range(100_000)))
        rng_370 = random.Random(3)
        dup_370 = [rng_370.randint(0, 9) for _ in range(100_000)]
        expected_370 = sorted(dup_370)
        quicksort_improved(dup_370)
        self.assertEqual(dup_370, expected_370)

    def test_improved_recursion_depth_is_logarithmic(self):
        # allow only 60 extra stack frames: log2(100,000) is about 17,
        # so an O(log n) depth fits easily, but an O(n) depth would crash
        old_limit_370 = sys.getrecursionlimit()
        sys.setrecursionlimit(len(inspect.stack()) + 60)
        try:
            for data_370 in (list(range(100_000)),
                             list(range(100_000, 0, -1)),
                             [7] * 100_000):
                expected_370 = sorted(data_370)
                quicksort_improved(data_370, cutoff=1)
                self.assertEqual(data_370, expected_370)
        finally:
            sys.setrecursionlimit(old_limit_370)

    def test_bad_cutoff(self):
        with self.assertRaises(ValueError):
            quicksort_improved([3, 2, 1], cutoff=0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
