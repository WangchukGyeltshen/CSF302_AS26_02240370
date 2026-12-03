"""
CSF302 Lab 5 - Q2: Counting Sort and Radix Sort
Student: Wangchuk Gyeltshen (02240370)

Usage:
    python counting-and-radix-sort.py            run everything
    python counting-and-radix-sort.py stability  only the stability demo (Q2.7)
    python counting-and-radix-sort.py k          only the vary-k experiment (Q2.4)
    python counting-and-radix-sort.py n          only the vary-n experiment (Q2.5)
"""
import csv
import importlib.util
import os
import random
import sys
import time

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

STUDENT_ID_370 = "02240370"

# ---------------------------------------------------------------
# Q2.3 Load Merge_Sort_370 from my Lab 1 file (no copy of the code)
# ---------------------------------------------------------------
sys.dont_write_bytecode = True     # don't leave a __pycache__ folder in Lab1_AS26
LAB1_FILE_370 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                             "Lab1_AS26", "Lab1_Q2_Bubble_Sort_AND_Merge_Sort.py")
spec_370 = importlib.util.spec_from_file_location("lab1_sorts_370", LAB1_FILE_370)
lab1_370 = importlib.util.module_from_spec(spec_370)
spec_370.loader.exec_module(lab1_370)
Merge_Sort_370 = lab1_370.Merge_Sort_370


# ---------------------------------------------------------------
# Q2.1 Stable counting sort
# ---------------------------------------------------------------
def counting_sort_by_keys_370(items_370, keys_370, k_370):
    """Stable sort of items by integer keys in 0..k. O(n + k)."""
    count_370 = [0] * (k_370 + 1)
    for key_370 in keys_370:                     # 1. count each key
        count_370[key_370] += 1
    total_370 = 0
    for v_370 in range(k_370 + 1):               # 2. prefix sums: end position of each key
        total_370 += count_370[v_370]
        count_370[v_370] = total_370
    output_370 = [None] * len(items_370)
    # 3. walk from the RIGHT so equal keys keep their original order (stable)
    for idx_370 in range(len(items_370) - 1, -1, -1):
        key_370 = keys_370[idx_370]
        count_370[key_370] -= 1
        output_370[count_370[key_370]] = items_370[idx_370]
    return output_370


def counting_sort_370(arr_370, k_370):
    """Sort integers in the range 0..k."""
    if any(x_370 < 0 or x_370 > k_370 for x_370 in arr_370):
        raise ValueError("all values must be in the range 0..k")
    return counting_sort_by_keys_370(arr_370, arr_370, k_370)


# ---------------------------------------------------------------
# Q2.2 LSD radix sort (counting sort on each digit)
# ---------------------------------------------------------------
def radix_sort_base10_370(arr_370):
    if not arr_370:
        return []
    max_370 = max(arr_370)
    exp_370 = 1
    out_370 = list(arr_370)
    while max_370 // exp_370 > 0:
        digits_370 = [(x_370 // exp_370) % 10 for x_370 in out_370]
        out_370 = counting_sort_by_keys_370(out_370, digits_370, 9)
        exp_370 *= 10
    return out_370


def radix_sort_base256_370(arr_370):
    """Base 256: each 'digit' is one byte, taken with shifts and a mask."""
    if not arr_370:
        return []
    max_370 = max(arr_370)
    shift_370 = 0
    out_370 = list(arr_370)
    while (max_370 >> shift_370) > 0:
        digits_370 = [(x_370 >> shift_370) & 255 for x_370 in out_370]
        out_370 = counting_sort_by_keys_370(out_370, digits_370, 255)
        shift_370 += 8
    return out_370


def time_sort_370(func_370, *args_370):
    t0_370 = time.perf_counter()
    result_370 = func_370(*args_370)
    return result_370, time.perf_counter() - t0_370


# ---------------------------------------------------------------
# Q2.7 Stability demonstration
# ---------------------------------------------------------------
def stability_demo_370():
    print("=" * 78)
    print("Q2.7 Stability: sorting (key, original index) pairs")
    print("=" * 78)
    random.seed(370)
    keys_370 = [random.randint(0, 4) for _ in range(12)]
    pairs_370 = [(k_370, i_370) for i_370, k_370 in enumerate(keys_370)]
    sorted_pairs_370 = counting_sort_by_keys_370(pairs_370,
                                                 [p[0] for p in pairs_370], 4)
    print("Input :", pairs_370)
    print("Output:", sorted_pairs_370)
    for key_370 in range(5):
        idx_370 = [p[1] for p in sorted_pairs_370 if p[0] == key_370]
        print(f"  key {key_370}: original indices {idx_370}")

    # bigger automatic check
    big_370 = [(random.randint(0, 50), i_370) for i_370 in range(100_000)]
    big_sorted_370 = counting_sort_by_keys_370(big_370, [p[0] for p in big_370], 50)
    stable_370 = all(
        (a_370[0] < b_370[0]) or (a_370[0] == b_370[0] and a_370[1] < b_370[1])
        for a_370, b_370 in zip(big_sorted_370, big_sorted_370[1:]))
    print(f"\n100,000 pairs, keys 0..50: equal keys stay in original order -> {stable_370}")
    print(f"Matches Python's stable sorted(): {big_sorted_370 == sorted(big_370, key=lambda p: p[0])}\n")


# ---------------------------------------------------------------
# Q2.4 n = 100,000, vary k
# ---------------------------------------------------------------
def vary_k_370():
    print("=" * 78)
    print("Q2.4 n = 100,000, vary k (time in seconds)")
    print("=" * 78)
    random.seed(370)
    n_370 = 100_000
    rows_370 = []
    print(f"{'k':>10} | {'counting':>9} {'radix 10':>9} {'radix 256':>9} "
          f"{'merge (L1)':>10} | correct")
    for k_370 in [10, 10**3, 10**5, 10**7]:
        arr_370 = [random.randint(0, k_370) for _ in range(n_370)]
        expected_370 = sorted(arr_370)
        r1_370, t_count_370 = time_sort_370(counting_sort_370, arr_370, k_370)
        r2_370, t_r10_370 = time_sort_370(radix_sort_base10_370, arr_370)
        r3_370, t_r256_370 = time_sort_370(radix_sort_base256_370, arr_370)
        r4_370, t_merge_370 = time_sort_370(Merge_Sort_370, arr_370)
        ok_370 = r1_370 == r2_370 == r3_370 == r4_370 == expected_370
        rows_370.append([k_370, t_count_370, t_r10_370, t_r256_370, t_merge_370])
        print(f"{k_370:>10,} | {t_count_370:>9.4f} {t_r10_370:>9.4f} "
              f"{t_r256_370:>9.4f} {t_merge_370:>10.4f} | {'YES' if ok_370 else 'NO'}",
              flush=True)
    save_and_plot_370(rows_370, "k", "counting_vary_k_370",
                      ["Counting sort", "Radix base 10", "Radix base 256",
                       "Merge sort (Lab 1)"],
                      "Value range k (n = 100,000)")


# ---------------------------------------------------------------
# Q2.5 k = 10^9, vary n
# ---------------------------------------------------------------
def vary_n_370():
    print("=" * 78)
    print("Q2.5 k = 10^9, vary n (time in seconds)")
    print("=" * 78)
    random.seed(370)
    k_370 = 10**9
    rows_370 = []
    print(f"{'n':>10} | {'radix 10':>9} {'radix 256':>9} {'merge (L1)':>10} | correct")
    for n_370 in [10_000, 20_000, 50_000, 100_000, 200_000, 500_000, 1_000_000]:
        arr_370 = [random.randint(0, k_370) for _ in range(n_370)]
        expected_370 = sorted(arr_370)
        r1_370, t_r10_370 = time_sort_370(radix_sort_base10_370, arr_370)
        r2_370, t_r256_370 = time_sort_370(radix_sort_base256_370, arr_370)
        r3_370, t_merge_370 = time_sort_370(Merge_Sort_370, arr_370)
        ok_370 = r1_370 == r2_370 == r3_370 == expected_370
        rows_370.append([n_370, t_r10_370, t_r256_370, t_merge_370])
        print(f"{n_370:>10,} | {t_r10_370:>9.4f} {t_r256_370:>9.4f} "
              f"{t_merge_370:>10.4f} | {'YES' if ok_370 else 'NO'}", flush=True)
    save_and_plot_370(rows_370, "n", "radix_vary_n_370",
                      ["Radix base 10", "Radix base 256", "Merge sort (Lab 1)"],
                      "Input size n (k = 10^9)")


def save_and_plot_370(rows_370, xname_370, stem_370, labels_370, xlabel_370):
    with open(f"{stem_370}.csv", "w", newline="") as f_370:
        w_370 = csv.writer(f_370)
        w_370.writerow([xname_370] + labels_370)
        w_370.writerows(rows_370)
    xs_370 = [r[0] for r in rows_370]
    plt.figure(figsize=(8, 5))
    for col_370, label_370 in enumerate(labels_370, start=1):
        plt.loglog(xs_370, [r[col_370] for r in rows_370], "o-", label=label_370)
    plt.xlabel(xlabel_370)
    plt.ylabel("Time (seconds)")
    plt.title(f"{', '.join(labels_370[:-1])} vs merge sort ({STUDENT_ID_370})",
              fontsize=10)
    plt.grid(True, which="both", alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig(f"{stem_370}.png", dpi=150)
    plt.close()
    print(f"Saved {stem_370}.csv and {stem_370}.png\n")


if __name__ == "__main__":
    print(f"CSF302 Lab 5 Q2 - Student {STUDENT_ID_370}\n")
    mode_370 = sys.argv[1] if len(sys.argv) > 1 else "all"
    if mode_370 in ("all", "stability"):
        stability_demo_370()
    if mode_370 in ("all", "k"):
        vary_k_370()
    if mode_370 in ("all", "n"):
        vary_n_370()
