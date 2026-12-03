"""
CSF302 Lab 7 - Q4: Randomized Algorithms
Student: Wangchuk Gyeltshen (02240370)
"""
import csv
import math
import random
import time

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

STUDENT_ID_370 = "02240370"


# ---------------------------------------------------------------
# Q4.1 Randomized quickselect
# ---------------------------------------------------------------
def quickselect_370(arr_370, k_370, counter_370=None):
    """k-th smallest element, k counted from 0. Random pivot, Lomuto partition,
    then keep only the side that contains position k. Expected O(n)."""
    if not 0 <= k_370 < len(arr_370):
        raise ValueError("k out of range")
    a_370 = list(arr_370)                     # do not change the caller's list
    lo_370, hi_370 = 0, len(a_370) - 1
    comps_370 = 0
    while True:
        if lo_370 == hi_370:
            break
        p_370 = random.randint(lo_370, hi_370)
        a_370[p_370], a_370[hi_370] = a_370[hi_370], a_370[p_370]
        pivot_370 = a_370[hi_370]
        store_370 = lo_370
        for i_370 in range(lo_370, hi_370):
            if a_370[i_370] < pivot_370:
                a_370[store_370], a_370[i_370] = a_370[i_370], a_370[store_370]
                store_370 += 1
        a_370[store_370], a_370[hi_370] = a_370[hi_370], a_370[store_370]
        comps_370 += hi_370 - lo_370
        if k_370 == store_370:
            break
        if k_370 < store_370:
            hi_370 = store_370 - 1
        else:
            lo_370 = store_370 + 1
    if counter_370 is not None:
        counter_370[0] += comps_370
    return a_370[k_370]


def quickselect_timing_370():
    print("=" * 78)
    print("Q4.1 Quickselect vs sort-then-index (k = n/2, the median; average of 3 runs)")
    print("=" * 78)
    random.seed(370)
    rows_370 = []
    print(f"{'n':>9} | {'quickselect (s)':>15} {'sorted()[k] (s)':>15} | "
          f"{'comparisons':>12} {'comps / n':>9} | same")
    for n_370 in [10_000, 20_000, 50_000, 100_000, 200_000, 500_000, 1_000_000]:
        t_qs_370 = t_sort_370 = 0.0
        comps_370 = [0]
        ok_370 = True
        for _ in range(3):
            data_370 = [random.randint(0, 10**9) for _ in range(n_370)]
            k_370 = n_370 // 2
            t0_370 = time.perf_counter()
            q_370 = quickselect_370(data_370, k_370, comps_370)
            t_qs_370 += time.perf_counter() - t0_370
            t0_370 = time.perf_counter()
            s_370 = sorted(data_370)[k_370]
            t_sort_370 += time.perf_counter() - t0_370
            ok_370 &= q_370 == s_370
        avg_comps_370 = comps_370[0] / 3
        rows_370.append([n_370, t_qs_370 / 3, t_sort_370 / 3, avg_comps_370])
        print(f"{n_370:>9,} | {t_qs_370 / 3:>15.4f} {t_sort_370 / 3:>15.4f} | "
              f"{avg_comps_370:>12,.0f} {avg_comps_370 / n_370:>9.2f} | "
              f"{'YES' if ok_370 else 'NO'}", flush=True)

    with open("quickselect_timing_370.csv", "w", newline="") as f_370:
        w_370 = csv.writer(f_370)
        w_370.writerow(["n", "quickselect_s", "sort_s", "avg_comparisons"])
        w_370.writerows(rows_370)
    ns_370 = [r[0] for r in rows_370]
    plt.figure(figsize=(8, 5))
    plt.loglog(ns_370, [r[1] for r in rows_370], "o-", label="Quickselect (Python)  O(n)")
    plt.loglog(ns_370, [r[2] for r in rows_370], "s-",
               label="sorted()[k] (built-in, C)  O(n log n)")
    plt.xlabel("n")
    plt.ylabel("Time (seconds)")
    plt.title(f"Finding the median: quickselect vs sorting ({STUDENT_ID_370})")
    plt.grid(True, which="both", alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig("quickselect_timing_370.png", dpi=150)
    plt.close()
    print("\nSaved quickselect_timing_370.csv and quickselect_timing_370.png\n")


# ---------------------------------------------------------------
# Q4.2 Miller-Rabin vs trial division
# ---------------------------------------------------------------
def miller_rabin_370(n_370, rounds_370=20):
    """Write n - 1 = 2^s * d with d odd. In each round pick a random base a and
    look at a^d, a^(2d), ... mod n. A prime always passes. A composite is caught
    (a is a 'witness') unless a is one of the few 'strong liars'."""
    if n_370 < 2:
        return False
    if n_370 in (2, 3):
        return True
    if n_370 % 2 == 0:
        return False
    s_370, d_370 = 0, n_370 - 1
    while d_370 % 2 == 0:
        s_370 += 1
        d_370 //= 2
    for _ in range(rounds_370):
        a_370 = random.randrange(2, n_370 - 1)            # base in [2, n-2]
        x_370 = pow(a_370, d_370, n_370)
        if x_370 in (1, n_370 - 1):
            continue                                       # this round passes
        for _ in range(s_370 - 1):
            x_370 = pow(x_370, 2, n_370)
            if x_370 == n_370 - 1:
                break                                      # passes
        else:
            return False                                   # a is a witness: composite
    return True                                            # probably prime


def trial_division_370(n_370):
    """Try every divisor up to sqrt(n). Always correct, but O(sqrt n)."""
    if n_370 < 2:
        return False
    if n_370 % 2 == 0:
        return n_370 == 2
    limit_370 = math.isqrt(n_370)
    d_370 = 3
    while d_370 <= limit_370:
        if n_370 % d_370 == 0:
            return False
        d_370 += 2
    return True


def compare_numbers_370(label_370, numbers_370):
    print(f"{label_370}")
    print(f"{'n':>15} | {'Miller-Rabin':>12} {'MR (s)':>9} | {'trial div':>9} "
          f"{'TD (s)':>9} | agree")
    t_mr_total_370 = t_td_total_370 = 0.0
    agree_370 = True
    for n_370 in numbers_370:
        t0_370 = time.perf_counter()
        mr_370 = miller_rabin_370(n_370)
        t_mr_370 = time.perf_counter() - t0_370
        t0_370 = time.perf_counter()
        td_370 = trial_division_370(n_370)
        t_td_370 = time.perf_counter() - t0_370
        t_mr_total_370 += t_mr_370
        t_td_total_370 += t_td_370
        agree_370 &= mr_370 == td_370
        print(f"{n_370:>15,} | {'prime' if mr_370 else 'composite':>12} {t_mr_370:>9.6f} | "
              f"{'prime' if td_370 else 'composite':>9} {t_td_370:>9.6f} | "
              f"{'YES' if mr_370 == td_370 else 'NO'}")
    print(f"Totals: Miller-Rabin {t_mr_total_370:.4f} s, trial division "
          f"{t_td_total_370:.4f} s, all agree = {agree_370}\n")


def primality_demo_370():
    print("=" * 78)
    print("Q4.2 Miller-Rabin (20 rounds) vs trial division on 12-digit numbers")
    print("=" * 78)
    random.seed(370)
    numbers_370 = [random.randint(10**11, 10**12 - 1) for _ in range(20)]
    compare_numbers_370("20 random 12-digit numbers:", numbers_370)

    # random numbers are mostly composite with a small factor, which is the
    # easy case for trial division, so also test 5 random 12-digit primes
    primes_370 = []
    while len(primes_370) < 5:
        candidate_370 = random.randint(10**11, 10**12 - 1)
        if trial_division_370(candidate_370):
            primes_370.append(candidate_370)
    compare_numbers_370("Extra: 5 random 12-digit primes (worst case for trial division):",
                        primes_370)


# ---------------------------------------------------------------
# Q4.3 One round on the Carmichael number 561
# ---------------------------------------------------------------
def is_strong_liar_370(a_370, n_370):
    """True if base a makes one Miller-Rabin round say 'prime' for n."""
    s_370, d_370 = 0, n_370 - 1
    while d_370 % 2 == 0:
        s_370 += 1
        d_370 //= 2
    x_370 = pow(a_370, d_370, n_370)
    if x_370 in (1, n_370 - 1):
        return True
    for _ in range(s_370 - 1):
        x_370 = pow(x_370, 2, n_370)
        if x_370 == n_370 - 1:
            return True
    return False


def carmichael_demo_370():
    print("=" * 78)
    print("Q4.3 Miller-Rabin with 1 round on 561 = 3 x 11 x 17, run 1,000 times")
    print("=" * 78)
    random.seed(370)
    n_370 = 561
    fermat_370 = all(pow(a, n_370 - 1, n_370) == 1
                     for a in range(2, n_370 - 1) if math.gcd(a, n_370) == 1)
    print(f"Fermat test a^560 = 1 (mod 561) for every a coprime to 561: {fermat_370}")
    answers_370 = [miller_rabin_370(n_370, rounds_370=1) for _ in range(1000)]
    prime_count_370 = sum(answers_370)
    print(f"Answered 'prime'     : {prime_count_370} of 1,000 ({prime_count_370 / 10:.1f}%)")
    print(f"Answered 'composite' : {1000 - prime_count_370} of 1,000")

    liars_370 = [a for a in range(2, n_370 - 1) if is_strong_liar_370(a, n_370)]
    expected_370 = len(liars_370) / (n_370 - 3)
    print(f"\nBases in [2, 559] that make one round say 'prime' (strong liars): "
          f"{len(liars_370)} of {n_370 - 3}")
    print(f"  {liars_370}")
    print(f"Exact chance of 'prime' in one round = {len(liars_370)}/{n_370 - 3} "
          f"= {expected_370:.2%}  (expected about {expected_370 * 1000:.0f} of 1,000)")
    print(f"Theory bound for any composite: at most 1/4 = 25%")
    print(f"Chance of being fooled with 20 rounds: ({len(liars_370)}/{n_370 - 3})^20 "
          f"= {expected_370 ** 20:.1e}\n")


if __name__ == "__main__":
    print(f"CSF302 Lab 7 Q4 - Student {STUDENT_ID_370}\n")
    quickselect_timing_370()
    primality_demo_370()
    carmichael_demo_370()
