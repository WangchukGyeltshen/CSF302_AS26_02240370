"""
CSF302 Assignment 4 - Part B
Student: Wangchuk Gyeltshen (02240370)
Tests for booking.py. Run with:  python -m unittest test_booking -v
"""

import random
import unittest

from booking import (best_schedule, brute_force, greedy_earliest_finish,
                     greedy_highest_fee)

ALL_FUNCS_370 = [greedy_earliest_finish, greedy_highest_fee, best_schedule, brute_force]


def random_requests(rng_370, n_370, equal_fee_370=None):
    reqs_370 = []
    for _ in range(n_370):
        s_370 = rng_370.randint(0, 20)
        f_370 = s_370 + rng_370.randint(1, 8)
        fee_370 = equal_fee_370 if equal_fee_370 is not None else rng_370.randint(1, 20) * 500
        reqs_370.append((s_370, f_370, fee_370))
    return reqs_370


class TestBooking(unittest.TestCase):

    def check_valid(self, requests_370, result_370):
        """chosen must be sorted, unique, non-overlapping, and add up to total."""
        total_370, chosen_370 = result_370
        self.assertEqual(chosen_370, sorted(set(chosen_370)))
        for a_370 in range(len(chosen_370)):
            for b_370 in range(a_370 + 1, len(chosen_370)):
                r1_370 = requests_370[chosen_370[a_370]]
                r2_370 = requests_370[chosen_370[b_370]]
                self.assertTrue(r1_370[1] <= r2_370[0] or r2_370[1] <= r1_370[0],
                                msg=f"overlap {r1_370} {r2_370}")
        self.assertEqual(total_370, sum(requests_370[k][2] for k in chosen_370))

    # ---- handout example ----
    def test_handout_example(self):
        reqs_370 = [(9, 12, 3000), (10, 16, 8000), (13, 17, 4000), (12, 14, 2500), (16, 18, 2000)]
        self.assertEqual(greedy_earliest_finish(reqs_370), (7500, [0, 3, 4]))
        self.assertEqual(best_schedule(reqs_370), (10000, [1, 4]))
        self.assertEqual(brute_force(reqs_370)[0], 10000)

    # ---- 500+ random inputs of 0 to 10 requests ----
    def test_dp_matches_brute_force(self):
        rng_370 = random.Random(370)
        for _ in range(1000):
            reqs_370 = random_requests(rng_370, rng_370.randint(0, 10))
            dp_370 = best_schedule(reqs_370)
            bf_370 = brute_force(reqs_370)
            self.check_valid(reqs_370, dp_370)
            self.check_valid(reqs_370, bf_370)
            self.assertEqual(dp_370[0], bf_370[0], msg=str(reqs_370))

    def test_greedy_results_are_valid_and_never_above_optimum(self):
        rng_370 = random.Random(2240370)
        for _ in range(500):
            reqs_370 = random_requests(rng_370, rng_370.randint(0, 10))
            best_370 = best_schedule(reqs_370)[0]
            for g_370 in (greedy_earliest_finish, greedy_highest_fee):
                res_370 = g_370(reqs_370)
                self.check_valid(reqs_370, res_370)
                self.assertLessEqual(res_370[0], best_370)

    # ---- edge cases ----
    def test_no_requests(self):
        for f_370 in ALL_FUNCS_370:
            self.assertEqual(f_370([]), (0, []))

    def test_one_request(self):
        for f_370 in ALL_FUNCS_370:
            self.assertEqual(f_370([(9, 17, 5000)]), (5000, [0]))

    def test_all_overlapping(self):
        # every request contains hour 10-11, so only one can be accepted
        reqs_370 = [(8, 12, 3000), (10, 11, 1000), (9, 14, 6000), (7, 18, 4500)]
        self.assertEqual(best_schedule(reqs_370), (6000, [2]))
        self.assertEqual(brute_force(reqs_370), (6000, [2]))
        for f_370 in ALL_FUNCS_370:
            self.assertEqual(len(f_370(reqs_370)[1]), 1)

    def test_none_overlapping(self):
        reqs_370 = [(16, 18, 2000), (8, 9, 500), (12, 14, 3000), (10, 11, 1500)]
        for f_370 in ALL_FUNCS_370:
            self.assertEqual(f_370(reqs_370), (7000, [0, 1, 2, 3]))

    def test_back_to_back(self):
        # each event starts exactly when the previous one ends: all fit
        reqs_370 = [(12, 14, 2000), (8, 10, 1000), (14, 18, 5000), (10, 12, 1500)]
        for f_370 in ALL_FUNCS_370:
            self.assertEqual(f_370(reqs_370), (9500, [0, 1, 2, 3]))

    def test_zero_fee_and_zero_length(self):
        reqs_370 = [(10, 10, 0), (10, 12, 100), (9, 10, 50)]
        self.assertEqual(best_schedule(reqs_370)[0], brute_force(reqs_370)[0])

    # ---- equal fees: greedy earliest finish is optimal ----
    def test_equal_fees_greedy_earliest_finish_is_optimal(self):
        rng_370 = random.Random(37)
        for _ in range(1000):
            reqs_370 = random_requests(rng_370, rng_370.randint(0, 12), equal_fee_370=1000)
            self.assertEqual(greedy_earliest_finish(reqs_370)[0], brute_force(reqs_370)[0],
                             msg=str(reqs_370))

    # ---- Part C counterexamples ----
    def test_counterexample_earliest_finish(self):
        reqs_370 = [(9, 11, 1000), (10, 18, 20000)]
        self.assertEqual(greedy_earliest_finish(reqs_370), (1000, [0]))
        self.assertEqual(best_schedule(reqs_370), (20000, [1]))

    def test_counterexample_highest_fee(self):
        reqs_370 = [(8, 18, 10000), (8, 13, 6000), (13, 18, 6000)]
        self.assertEqual(greedy_highest_fee(reqs_370), (10000, [0]))
        self.assertEqual(best_schedule(reqs_370), (12000, [1, 2]))

    # ---- bad input ----
    def test_bad_input(self):
        with self.assertRaises(ValueError):
            best_schedule([(12, 9, 100)])
        with self.assertRaises(ValueError):
            brute_force([(0, 1, 1)] * 16)


if __name__ == "__main__":
    unittest.main(verbosity=2)
