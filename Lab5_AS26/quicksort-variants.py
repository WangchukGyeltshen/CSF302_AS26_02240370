"""
CSF302 Lab 5 - Q1: Quicksort Variants
Student: Wangchuk Gyeltshen (02240370)

Usage:
    python quicksort-variants.py              run all four input types
    python quicksort-variants.py sorted       run one input type only
    (random, sorted, reverse, duplicates)
Each run saves quicksort_<type>_370.csv. Once all four CSV files exist,
the combined graph quicksort_graph_370.png is drawn.
"""
import csv
import os
import random
import sys
import time

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

STUDENT_ID_370 = "02240370"
SIZES_370 = [1000, 2000, 4000, 8000, 16000]
INPUT_TYPES_370 = ["random", "sorted", "reverse", "duplicates"]


# ---------------------------------------------------------------
# Q1.1 Lomuto partition (last element as pivot)
# ---------------------------------------------------------------
def lomuto_partition_370(a_370, lo_370, hi_370):
    """Returns (pivot index, comparisons). Uses a[j] <= pivot as in notes 5.3."""
    pivot_370 = a_370[hi_370]
    i_370 = lo_370 - 1
    for j_370 in range(lo_370, hi_370):
        if a_370[j_370] <= pivot_370:
            i_370 += 1
            a_370[i_370], a_370[j_370] = a_370[j_370], a_370[i_370]
    a_370[i_370 + 1], a_370[hi_370] = a_370[hi_370], a_370[i_370 + 1]
    # the loop compares every element in lo..hi-1 with the pivot exactly once
    return i_370 + 1, hi_370 - lo_370


def quicksort_lomuto_370(a_370):
    comps_370 = [0]

    def sort_range_370(lo_370, hi_370):
        while lo_370 < hi_370:
            p_370, c_370 = lomuto_partition_370(a_370, lo_370, hi_370)
            comps_370[0] += c_370
            # Q1.7 recurse on the smaller side, loop on the larger side
            if p_370 - lo_370 < hi_370 - p_370:
                sort_range_370(lo_370, p_370 - 1)
                lo_370 = p_370 + 1
            else:
                sort_range_370(p_370 + 1, hi_370)
                hi_370 = p_370 - 1

    sort_range_370(0, len(a_370) - 1)
    return comps_370[0]


# ---------------------------------------------------------------
# Q1.2 Hoare partition (middle element moved to lo, as in notes 5.3)
# ---------------------------------------------------------------
def hoare_partition_370(a_370, lo_370, hi_370):
    mid_370 = (lo_370 + hi_370) // 2
    a_370[lo_370], a_370[mid_370] = a_370[mid_370], a_370[lo_370]
    pivot_370 = a_370[lo_370]
    i_370, j_370 = lo_370 - 1, hi_370 + 1
    comps_370 = 0
    while True:
        j_370 -= 1
        comps_370 += 1
        while a_370[j_370] > pivot_370:
            j_370 -= 1
            comps_370 += 1
        i_370 += 1
        comps_370 += 1
        while a_370[i_370] < pivot_370:
            i_370 += 1
            comps_370 += 1
        if i_370 < j_370:
            a_370[i_370], a_370[j_370] = a_370[j_370], a_370[i_370]
        else:
            return j_370, comps_370


def quicksort_hoare_370(a_370):
    comps_370 = [0]

    def sort_range_370(lo_370, hi_370):
        while lo_370 < hi_370:
            j_370, c_370 = hoare_partition_370(a_370, lo_370, hi_370)
            comps_370[0] += c_370
            # Hoare splits into [lo, j] and [j+1, hi]
            if j_370 - lo_370 < hi_370 - j_370:
                sort_range_370(lo_370, j_370)
                lo_370 = j_370 + 1
            else:
                sort_range_370(j_370 + 1, hi_370)
                hi_370 = j_370

    sort_range_370(0, len(a_370) - 1)
    return comps_370[0]


# ---------------------------------------------------------------
# Q1.3 Randomised quicksort (random pivot, then Lomuto partition)
# ---------------------------------------------------------------
def quicksort_randomised_370(a_370):
    comps_370 = [0]

    def sort_range_370(lo_370, hi_370):
        while lo_370 < hi_370:
            r_370 = random.randint(lo_370, hi_370)
            a_370[r_370], a_370[hi_370] = a_370[hi_370], a_370[r_370]
            p_370, c_370 = lomuto_partition_370(a_370, lo_370, hi_370)
            comps_370[0] += c_370
            if p_370 - lo_370 < hi_370 - p_370:
                sort_range_370(lo_370, p_370 - 1)
                lo_370 = p_370 + 1
            else:
                sort_range_370(p_370 + 1, hi_370)
                hi_370 = p_370 - 1

    sort_range_370(0, len(a_370) - 1)
    return comps_370[0]


# ---------------------------------------------------------------
# Q1.4 Three-way (Dutch national flag) quicksort, pivot A[lo]
# ---------------------------------------------------------------
def three_way_partition_370(a_370, lo_370, hi_370):
    """Splits into < pivot | == pivot | > pivot. Returns (lt, gt, comparisons)."""
    pivot_370 = a_370[lo_370]
    lt_370, i_370, gt_370 = lo_370, lo_370 + 1, hi_370
    comps_370 = 0
    while i_370 <= gt_370:
        comps_370 += 1
        if a_370[i_370] < pivot_370:
            a_370[lt_370], a_370[i_370] = a_370[i_370], a_370[lt_370]
            lt_370 += 1
            i_370 += 1
        else:
            comps_370 += 1
            if a_370[i_370] > pivot_370:
                a_370[i_370], a_370[gt_370] = a_370[gt_370], a_370[i_370]
                gt_370 -= 1          # do not move i: the swapped-in value is unchecked
            else:
                i_370 += 1
    return lt_370, gt_370, comps_370


def quicksort_three_way_370(a_370):
    comps_370 = [0]

    def sort_range_370(lo_370, hi_370):
        while lo_370 < hi_370:
            lt_370, gt_370, c_370 = three_way_partition_370(a_370, lo_370, hi_370)
            comps_370[0] += c_370
            # the middle block [lt, gt] is already in place
            if lt_370 - lo_370 < hi_370 - gt_370:
                sort_range_370(lo_370, lt_370 - 1)
                lo_370 = gt_370 + 1
            else:
                sort_range_370(gt_370 + 1, hi_370)
                hi_370 = lt_370 - 1

    sort_range_370(0, len(a_370) - 1)
    return comps_370[0]


VARIANTS_370 = {
    "Lomuto": quicksort_lomuto_370,
    "Hoare": quicksort_hoare_370,
    "Randomised": quicksort_randomised_370,
    "Three-way": quicksort_three_way_370,
}


# ---------------------------------------------------------------
# Input generators
# ---------------------------------------------------------------
def make_input_370(kind_370, n_370):
    if kind_370 == "random":
        return [random.randint(0, 1_000_000) for _ in range(n_370)]
    if kind_370 == "sorted":
        return list(range(n_370))
    if kind_370 == "reverse":
        return list(range(n_370, 0, -1))
    if kind_370 == "duplicates":
        return [random.randint(0, 9) for _ in range(n_370)]
    raise ValueError(f"unknown input type {kind_370}")


# ---------------------------------------------------------------
# Q1.5, Q1.6, Q1.8 Experiment and table
# ---------------------------------------------------------------
def run_input_type_370(kind_370):
    random.seed(370)
    print("=" * 78)
    print(f"Input type: {kind_370}")
    print("=" * 78)
    print(f"{'n':>6} | {'variant':<11} | {'comparisons':>12} | {'time (s)':>9} | sorted?")
    rows_370 = []
    for n_370 in SIZES_370:
        base_370 = make_input_370(kind_370, n_370)
        expected_370 = sorted(base_370)
        for name_370, func_370 in VARIANTS_370.items():
            arr_370 = base_370.copy()
            t0_370 = time.perf_counter()
            comps_370 = func_370(arr_370)
            elapsed_370 = time.perf_counter() - t0_370
            ok_370 = arr_370 == expected_370
            rows_370.append([kind_370, n_370, name_370, comps_370, elapsed_370, ok_370])
            print(f"{n_370:>6} | {name_370:<11} | {comps_370:>12,} | "
                  f"{elapsed_370:>9.4f} | {'YES' if ok_370 else 'NO'}", flush=True)
        print("-" * 60)

    with open(f"quicksort_{kind_370}_370.csv", "w", newline="") as f_370:
        w_370 = csv.writer(f_370)
        w_370.writerow(["input", "n", "variant", "comparisons", "time_s", "correct"])
        w_370.writerows(rows_370)
    print(f"Saved quicksort_{kind_370}_370.csv\n")


def draw_graph_370():
    """Comparisons vs n for every input type (needs all four CSV files)."""
    files_370 = [f"quicksort_{k}_370.csv" for k in INPUT_TYPES_370]
    if not all(os.path.exists(f) for f in files_370):
        return
    fig_370, axes_370 = plt.subplots(2, 2, figsize=(13, 9))
    for ax_370, kind_370, file_370 in zip(axes_370.flat, INPUT_TYPES_370, files_370):
        with open(file_370) as f_370:
            data_370 = list(csv.DictReader(f_370))
        # different marker sizes and line styles so overlapping lines stay visible
        styles_370 = {"Lomuto": ("o-", 10), "Hoare": ("s--", 7),
                      "Randomised": ("^:", 6), "Three-way": ("x-.", 8)}
        for name_370 in VARIANTS_370:
            pts_370 = [r for r in data_370 if r["variant"] == name_370]
            fmt_370, size_370 = styles_370[name_370]
            ax_370.loglog([int(r["n"]) for r in pts_370],
                          [int(r["comparisons"]) for r in pts_370],
                          fmt_370, markersize=size_370, label=name_370)
        ns_370 = SIZES_370
        ax_370.loglog(ns_370, [n * n / 2 for n in ns_370], "k--", alpha=0.4,
                      label="n²/2")
        ax_370.set_title(f"{kind_370} input")
        ax_370.set_xlabel("n")
        ax_370.set_ylabel("comparisons")
        ax_370.grid(True, which="both", alpha=0.3)
        ax_370.legend(fontsize=8)
    fig_370.suptitle(f"Quicksort variants: comparisons vs n ({STUDENT_ID_370})")
    fig_370.tight_layout()
    fig_370.savefig("quicksort_graph_370.png", dpi=150)
    print("Saved quicksort_graph_370.png")


if __name__ == "__main__":
    print(f"CSF302 Lab 5 Q1 - Student {STUDENT_ID_370}\n")
    chosen_370 = sys.argv[1:] or INPUT_TYPES_370
    for kind_370 in chosen_370:
        run_input_type_370(kind_370)
    draw_graph_370()
