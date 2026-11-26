"""
CSF302 Assignment 4 - Part C
Student: Wangchuk Gyeltshen (02240370)
Run with:  python analysis.py
1. 1,000 random inputs of 50 requests: ratio of greedy revenue to optimal revenue.
2. 500 small random inputs (0 to 10 requests): how often each greedy rule is optimal.
Outputs: ratio_results.csv, ratio_summary.csv, ratio_histogram.png
"""

import csv
import random
import statistics

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from booking import best_schedule, greedy_earliest_finish, greedy_highest_fee

RULES_370 = {"Earliest finish": greedy_earliest_finish,
             "Highest fee": greedy_highest_fee}


def random_requests(rng_370, n_370):
    """Requests over one week (hour 0 to 168), 1 to 12 hours long,
    fee Nu 1,000 to Nu 20,000 in steps of Nu 500."""
    reqs_370 = []
    for _ in range(n_370):
        s_370 = rng_370.randint(0, 156)
        f_370 = s_370 + rng_370.randint(1, 12)
        fee_370 = rng_370.randint(2, 40) * 500
        reqs_370.append((s_370, f_370, fee_370))
    return reqs_370


def main():
    rng_370 = random.Random(370)
    ratios_370 = {name: [] for name in RULES_370}
    with open("ratio_results.csv", "w", newline="") as f_370:
        w_370 = csv.writer(f_370)
        w_370.writerow(["trial", "optimal", "earliest_finish", "highest_fee",
                        "ratio_earliest_finish", "ratio_highest_fee"])
        for t_370 in range(1000):
            reqs_370 = random_requests(rng_370, 50)
            opt_370 = best_schedule(reqs_370)[0]
            row_370 = [t_370, opt_370]
            rs_370 = []
            for name_370, func_370 in RULES_370.items():
                g_370 = func_370(reqs_370)[0]
                row_370.append(g_370)
                rs_370.append(g_370 / opt_370)
                ratios_370[name_370].append(g_370 / opt_370)
            w_370.writerow(row_370 + [f"{r:.4f}" for r in rs_370])

    # small inputs: how often is greedy exactly optimal?
    rng_small_370 = random.Random(2240370)
    small_ok_370 = {name: 0 for name in RULES_370}
    for _ in range(500):
        reqs_370 = random_requests(rng_small_370, rng_small_370.randint(0, 10))
        opt_370 = best_schedule(reqs_370)[0]
        for name_370, func_370 in RULES_370.items():
            if func_370(reqs_370)[0] == opt_370:
                small_ok_370[name_370] += 1

    with open("ratio_summary.csv", "w", newline="") as f_370:
        w_370 = csv.writer(f_370)
        w_370.writerow(["rule", "average_ratio", "worst_ratio", "best_ratio",
                        "optimal_in_1000_large", "optimal_in_500_small"])
        for name_370, rs_370 in ratios_370.items():
            exact_370 = sum(1 for r in rs_370 if abs(r - 1) < 1e-12)
            line_370 = [name_370, f"{statistics.mean(rs_370):.4f}", f"{min(rs_370):.4f}",
                        f"{max(rs_370):.4f}", exact_370, small_ok_370[name_370]]
            w_370.writerow(line_370)
            print(f"{name_370:16s} average {statistics.mean(rs_370):.4f}  "
                  f"worst {min(rs_370):.4f}  best {max(rs_370):.4f}  "
                  f"optimal in {exact_370}/1000 large, {small_ok_370[name_370]}/500 small")

    fig_370, ax_370 = plt.subplots(figsize=(8, 5))
    bins_370 = [0.40 + 0.02 * k for k in range(31)]
    ax_370.hist(ratios_370["Earliest finish"], bins=bins_370, alpha=0.65,
                color="#c0392b", label="Earliest finish")
    ax_370.hist(ratios_370["Highest fee"], bins=bins_370, alpha=0.65,
                color="#1f6fb2", label="Highest fee")
    for name_370, col_370 in (("Earliest finish", "#c0392b"), ("Highest fee", "#1f6fb2")):
        ax_370.axvline(statistics.mean(ratios_370[name_370]), color=col_370, linestyle="--",
                       label=f"{name_370} average = {statistics.mean(ratios_370[name_370]):.3f}")
    ax_370.set_xlabel("Greedy revenue / optimal revenue")
    ax_370.set_ylabel("Number of inputs (out of 1,000)")
    ax_370.set_title("Greedy revenue as a fraction of the optimum (50 requests per input)")
    ax_370.grid(True, alpha=0.3)
    ax_370.legend()
    fig_370.tight_layout()
    fig_370.savefig("ratio_histogram.png", dpi=150)


if __name__ == "__main__":
    main()
