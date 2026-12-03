"""
CSF302 Lab 6 - Q1: Rod Cutting
Student: Wangchuk Gyeltshen (02240370)
"""
import csv
import sys
import time

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

STUDENT_ID_370 = "02240370"
BASE_PRICES_370 = [1, 5, 8, 9, 10, 17, 17, 20, 24, 30]


def make_prices_370(max_len_370):
    """prices[i] = price of a piece of length i. prices[0] is a placeholder.
    For i > 10 the lab says p[i] = 3 * i."""
    prices_370 = [0] + BASE_PRICES_370[:]
    for i_370 in range(11, max_len_370 + 1):
        prices_370.append(3 * i_370)
    return prices_370


# ---------------------------------------------------------------
# Q1.1 Naive recursive solution
# ---------------------------------------------------------------
def cut_rod_naive_370(prices_370, n_370, calls_370):
    """Try every first piece i, then solve the rest (n - i) again from scratch."""
    calls_370[0] += 1
    if n_370 == 0:
        return 0
    best_370 = float("-inf")
    for i_370 in range(1, n_370 + 1):
        best_370 = max(best_370,
                       prices_370[i_370] + cut_rod_naive_370(prices_370, n_370 - i_370,
                                                             calls_370))
    return best_370


# ---------------------------------------------------------------
# Q1.2 Top-down memoized solution
# ---------------------------------------------------------------
def cut_rod_memo_370(prices_370, n_370, calls_370):
    """Same recursion, but each answer r[j] is saved and reused.
    Also saves first_cut[j] so the pieces can be listed."""
    revenue_370 = [None] * (n_370 + 1)        # None = not solved yet
    first_cut_370 = [0] * (n_370 + 1)

    def aux_370(j_370):
        calls_370[0] += 1
        if revenue_370[j_370] is not None:    # already solved: reuse it
            return revenue_370[j_370]
        if j_370 == 0:
            best_370 = 0
        else:
            best_370 = float("-inf")
            for i_370 in range(1, j_370 + 1):
                value_370 = prices_370[i_370] + aux_370(j_370 - i_370)
                if value_370 > best_370:      # strict > keeps the smallest first piece
                    best_370 = value_370
                    first_cut_370[j_370] = i_370
        revenue_370[j_370] = best_370
        return best_370

    return aux_370(n_370), pieces_from_cuts_370(first_cut_370, n_370)


# ---------------------------------------------------------------
# Q1.3 Bottom-up tabulated solution
# ---------------------------------------------------------------
def cut_rod_bottom_up_370(prices_370, n_370, steps_370):
    """Fill r[0], r[1], ..., r[n] in order. No recursion at all.
    steps counts how many (j, i) pairs the double loop checks."""
    r_370 = [0] * (n_370 + 1)
    s_370 = [0] * (n_370 + 1)                 # s[j] = best first piece for length j
    for j_370 in range(1, n_370 + 1):
        best_370 = float("-inf")
        for i_370 in range(1, j_370 + 1):
            steps_370[0] += 1
            if prices_370[i_370] + r_370[j_370 - i_370] > best_370:
                best_370 = prices_370[i_370] + r_370[j_370 - i_370]
                s_370[j_370] = i_370
        r_370[j_370] = best_370
    return r_370[n_370], pieces_from_cuts_370(s_370, n_370)


def pieces_from_cuts_370(first_cut_370, n_370):
    """Follow the first-cut array: take s[n], then solve n - s[n], ..."""
    pieces_370 = []
    while n_370 > 0:
        pieces_370.append(first_cut_370[n_370])
        n_370 -= first_cut_370[n_370]
    return pieces_370


# ---------------------------------------------------------------
# Q1.4 Revenue and pieces for n = 1..10
# ---------------------------------------------------------------
def revenue_table_370():
    print("=" * 78)
    print("Q1.4 Maximum revenue and pieces, n = 1 to 10")
    print("Prices: " + ", ".join(f"p{i}={p}" for i, p in
                                 enumerate(BASE_PRICES_370, start=1)))
    print("=" * 78)
    prices_370 = make_prices_370(10)
    print(f"{'n':>3} | {'naive':>5} {'memo':>5} {'bottom-up':>9} | pieces (memo)   "
          f"pieces (bottom-up)")
    for n_370 in range(1, 11):
        r1_370 = cut_rod_naive_370(prices_370, n_370, [0])
        r2_370, pieces_m_370 = cut_rod_memo_370(prices_370, n_370, [0])
        r3_370, pieces_b_370 = cut_rod_bottom_up_370(prices_370, n_370, [0])
        assert r1_370 == r2_370 == r3_370
        assert sum(prices_370[p] for p in pieces_b_370) == r3_370
        print(f"{n_370:>3} | {r1_370:>5} {r2_370:>5} {r3_370:>9} | "
              f"{str(pieces_m_370):<15} {pieces_b_370}")
    print()


# ---------------------------------------------------------------
# Q1.5 / Q1.6 Calls and time for n = 5, 10, 15, 20, 25
# ---------------------------------------------------------------
def time_it_370(func_370, *args_370):
    t0_370 = time.perf_counter()
    result_370 = func_370(*args_370)
    return result_370, time.perf_counter() - t0_370


def calls_experiment_370():
    print("=" * 78)
    print("Q1.5 Recursive calls and time (p[i] = 3i for i > 10)")
    print("=" * 78)
    prices_370 = make_prices_370(25)
    rows_370 = []
    print(f"{'n':>3} | {'naive calls':>12} {'memo calls':>11} {'bottom-up':>10} "
          f"{'loop steps':>11} | {'naive (s)':>10} {'memo (s)':>10} "
          f"{'b-up (s)':>10} | revenue")
    for n_370 in [5, 10, 15, 20, 25]:
        naive_calls_370, memo_calls_370, steps_370 = [0], [0], [0]
        r1_370, t1_370 = time_it_370(cut_rod_naive_370, prices_370, n_370, naive_calls_370)
        (r2_370, _), t2_370 = time_it_370(cut_rod_memo_370, prices_370, n_370, memo_calls_370)
        (r3_370, _), t3_370 = time_it_370(cut_rod_bottom_up_370, prices_370, n_370, steps_370)
        assert r1_370 == r2_370 == r3_370
        rows_370.append([n_370, naive_calls_370[0], memo_calls_370[0], 0,
                         steps_370[0], t1_370, t2_370, t3_370, r1_370])
        print(f"{n_370:>3} | {naive_calls_370[0]:>12,} {memo_calls_370[0]:>11,} "
              f"{0:>10} {steps_370[0]:>11,} | {t1_370:>10.4f} {t2_370:>10.6f} "
              f"{t3_370:>10.6f} | {r1_370}", flush=True)
    print("\nChecks: naive calls = 2^n, memo calls = 1 + n(n+1)/2, "
          "bottom-up loop steps = n(n+1)/2")
    for row_370 in rows_370:
        n_370 = row_370[0]
        print(f"  n = {n_370:>2}: 2^n = {2 ** n_370:>10,}  "
              f"1 + n(n+1)/2 = {1 + n_370 * (n_370 + 1) // 2:>4}  "
              f"n(n+1)/2 = {n_370 * (n_370 + 1) // 2:>4}")

    with open("rod_calls_370.csv", "w", newline="") as f_370:
        w_370 = csv.writer(f_370)
        w_370.writerow(["n", "naive_calls", "memo_calls", "bottom_up_calls",
                        "bottom_up_loop_steps", "naive_s", "memo_s", "bottom_up_s",
                        "revenue"])
        w_370.writerows(rows_370)

    ns_370 = [r[0] for r in rows_370]
    fig_370, (ax1_370, ax2_370) = plt.subplots(1, 2, figsize=(13, 5))
    ax1_370.semilogy(ns_370, [r[1] for r in rows_370], "o-", label="Naive recursive calls")
    ax1_370.semilogy(ns_370, [r[2] for r in rows_370], "s-", label="Memoized recursive calls")
    ax1_370.semilogy(ns_370, [r[4] for r in rows_370], "^-",
                     label="Bottom-up loop steps (0 calls)")
    ax1_370.set_title("Work done")
    ax1_370.set_ylabel("count (log scale)")
    ax2_370.semilogy(ns_370, [r[5] for r in rows_370], "o-", label="Naive")
    ax2_370.semilogy(ns_370, [r[6] for r in rows_370], "s-", label="Memoized")
    ax2_370.semilogy(ns_370, [r[7] for r in rows_370], "^-", label="Bottom-up")
    ax2_370.set_title("Execution time")
    ax2_370.set_ylabel("seconds (log scale)")
    for ax_370 in (ax1_370, ax2_370):
        ax_370.set_xlabel("rod length n")
        ax_370.set_xticks(ns_370)
        ax_370.grid(True, which="both", alpha=0.3)
        ax_370.legend()
    fig_370.suptitle(f"Rod cutting: naive vs memoized vs bottom-up ({STUDENT_ID_370})")
    fig_370.tight_layout()
    fig_370.savefig("rod_calls_370.png", dpi=150)
    print("\nSaved rod_calls_370.csv and rod_calls_370.png\n")


if __name__ == "__main__":
    print(f"CSF302 Lab 6 Q1 - Student {STUDENT_ID_370}\n")
    sys.setrecursionlimit(10_000)
    revenue_table_370()
    calls_experiment_370()
