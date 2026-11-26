"""
CSF302 Assignment 4 - Part A
Student: Wangchuk Gyeltshen (02240370)
Booking the community hall in Paro.

A request is (start, finish, fee) with start <= finish and fee >= 0.
Two requests fit together if one finishes no later than the other starts
(an event ending at 12 and one starting at 12 both fit).

Every function returns (total_fee, chosen), where chosen is the list of
ORIGINAL indices of the accepted requests in increasing order.
"""

from bisect import bisect_right
from itertools import combinations


def _check(requests_370):
    for s_370, f_370, fee_370 in requests_370:
        if s_370 > f_370:
            raise ValueError(f"start {s_370} is after finish {f_370}")
        if fee_370 < 0:
            raise ValueError("fees must not be negative")


def _fits(r1_370, r2_370):
    """True if the two requests do not overlap."""
    return r1_370[1] <= r2_370[0] or r2_370[1] <= r1_370[0]


# ---------------------------------------------------------------------------
# Greedy 1: earliest finish first - O(n log n)
# ---------------------------------------------------------------------------
def greedy_earliest_finish(requests_370):
    """Sort by finish time and accept each request that starts no earlier
    than the finish of the last accepted request."""
    _check(requests_370)
    order_370 = sorted(range(len(requests_370)),
                       key=lambda k: (requests_370[k][1], requests_370[k][0]))
    chosen_370 = []
    total_370 = 0
    last_finish_370 = float("-inf")
    for k_370 in order_370:
        s_370, f_370, fee_370 = requests_370[k_370]
        if s_370 >= last_finish_370:
            chosen_370.append(k_370)
            total_370 += fee_370
            last_finish_370 = f_370
    return total_370, sorted(chosen_370)


# ---------------------------------------------------------------------------
# Greedy 2: highest fee first - O(n^2)
# ---------------------------------------------------------------------------
def greedy_highest_fee(requests_370):
    """Sort by fee, highest first, and accept each request that fits with
    every request accepted so far."""
    _check(requests_370)
    order_370 = sorted(range(len(requests_370)),
                       key=lambda k: (-requests_370[k][2], requests_370[k][1]))
    chosen_370 = []
    total_370 = 0
    for k_370 in order_370:
        if all(_fits(requests_370[k_370], requests_370[c_370]) for c_370 in chosen_370):
            chosen_370.append(k_370)
            total_370 += requests_370[k_370][2]
    return total_370, sorted(chosen_370)


# ---------------------------------------------------------------------------
# Dynamic programming (weighted interval scheduling) - O(n log n)
# ---------------------------------------------------------------------------
def best_schedule(requests_370):
    """Sort by finish time (requests 1..n in that order).
    p(j) = the last request i < j with finish_i <= start_j (0 if none).
    OPT(0) = 0
    OPT(j) = max(OPT(j-1), fee_j + OPT(p(j)))
    Then walk back from OPT(n) to find which requests were taken."""
    _check(requests_370)
    n_370 = len(requests_370)
    order_370 = sorted(range(n_370),
                       key=lambda k: (requests_370[k][1], requests_370[k][0]))
    finishes_370 = [requests_370[k][1] for k in order_370]

    # p_370[j] for j = 1..n (1-based, p_370[0] unused)
    p_370 = [0] * (n_370 + 1)
    for j_370 in range(1, n_370 + 1):
        start_370 = requests_370[order_370[j_370 - 1]][0]
        # number of requests among 1..j-1 that finish no later than start_j
        p_370[j_370] = bisect_right(finishes_370, start_370, 0, j_370 - 1)

    opt_370 = [0] * (n_370 + 1)
    for j_370 in range(1, n_370 + 1):
        fee_370 = requests_370[order_370[j_370 - 1]][2]
        opt_370[j_370] = max(opt_370[j_370 - 1], fee_370 + opt_370[p_370[j_370]])

    # reconstruct
    chosen_370 = []
    j_370 = n_370
    while j_370 > 0:
        fee_370 = requests_370[order_370[j_370 - 1]][2]
        if fee_370 + opt_370[p_370[j_370]] > opt_370[j_370 - 1]:
            chosen_370.append(order_370[j_370 - 1])   # request j is in the optimum
            j_370 = p_370[j_370]
        else:
            j_370 -= 1                                 # request j is not needed
    return opt_370[n_370], sorted(chosen_370)


# ---------------------------------------------------------------------------
# Brute force: every subset - O(2^n * n log n), for checking only
# ---------------------------------------------------------------------------
def brute_force(requests_370):
    """Try every subset and keep the best one that has no overlaps."""
    _check(requests_370)
    n_370 = len(requests_370)
    if n_370 > 15:
        raise ValueError("brute_force is only for n <= 15")
    best_370 = (0, [])
    for size_370 in range(1, n_370 + 1):
        for subset_370 in combinations(range(n_370), size_370):
            by_start_370 = sorted(subset_370,
                                  key=lambda k: (requests_370[k][0], requests_370[k][1]))
            ok_370 = all(requests_370[by_start_370[t]][1] <= requests_370[by_start_370[t + 1]][0]
                         for t in range(len(by_start_370) - 1))
            if ok_370:
                total_370 = sum(requests_370[k][2] for k in subset_370)
                if total_370 > best_370[0]:
                    best_370 = (total_370, list(subset_370))
    return best_370


if __name__ == "__main__":
    reqs_370 = [(9, 12, 3000), (10, 16, 8000), (13, 17, 4000), (12, 14, 2500), (16, 18, 2000)]
    print("greedy_earliest_finish:", greedy_earliest_finish(reqs_370))
    print("greedy_highest_fee    :", greedy_highest_fee(reqs_370))
    print("best_schedule         :", best_schedule(reqs_370))
    print("brute_force           :", brute_force(reqs_370))
