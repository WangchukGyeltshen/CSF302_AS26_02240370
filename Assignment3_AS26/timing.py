"""
CSF302 Assignment 3 - Part C
Student: Wangchuk Gyeltshen (02240370)

Run each part separately:
    python timing.py main      # 3 input types, n = 1,000 ... 64,000  -> timing_<type>.csv, timing_graph.png
    python timing.py deep      # basic quicksort on sorted data with a raised recursion limit
                               #                                       -> basic_sorted_deep.csv, basic_sorted_quadratic.png
    python timing.py cutoff    # cutoff = 1 ... 64 on n = 100,000      -> cutoff_results.csv, cutoff_graph.png
    python timing.py builtin   # best version vs sorted(), n = 100,000 -> builtin_results.csv
    python timing.py compare   # count comparisons: improved vs sorted()
Each measurement runs in its own process, is the best of 3 runs on fresh
copies of the same data, and is stopped after 60 seconds.
"""

import csv
import multiprocessing as mp
import random
import sys
import threading
import time

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from sorts import quicksort_basic, quicksort_improved

LIMIT_370 = 60.0
SIZES_370 = [1000 * 2 ** k for k in range(7)]      # 1,000 ... 64,000
TYPES_370 = ["random", "sorted", "duplicates"]
BEST_CUTOFF_370 = 16                                # updated from the cutoff experiment


def make_data(kind_370, n_370, seed_370=370):
    rng_370 = random.Random(seed_370 + n_370)
    if kind_370 == "random":
        return [rng_370.randint(0, 1_000_000) for _ in range(n_370)]
    if kind_370 == "sorted":
        return list(range(n_370))
    if kind_370 == "duplicates":
        return [rng_370.randint(0, 9) for _ in range(n_370)]
    raise ValueError(kind_370)


def run_sort(name_370, data_370, cutoff_370):
    if name_370 == "basic":
        quicksort_basic(data_370)
    elif name_370 == "improved":
        quicksort_improved(data_370, cutoff=cutoff_370)
    elif name_370 == "sorted()":
        sorted(data_370)
    elif name_370 == "list.sort()":
        data_370.sort()


def _worker(name_370, data_370, cutoff_370, repeats_370, deep_370, queue_370):
    def job_370():
        try:
            best_370 = float("inf")
            for _ in range(repeats_370):
                copy_370 = data_370[:]
                start_370 = time.perf_counter()
                run_sort(name_370, copy_370, cutoff_370)
                best_370 = min(best_370, time.perf_counter() - start_370)
            queue_370.put(("ok", best_370))
        except RecursionError:
            queue_370.put(("RecursionError", None))
    if deep_370:
        # raise Python's recursion limit and give the thread a big C stack,
        # only to MEASURE how slow the basic version is on sorted data
        sys.setrecursionlimit(1_000_000)
        threading.stack_size(1024 * 1024 * 1024)
        t_370 = threading.Thread(target=job_370)
        t_370.start()
        t_370.join()
    else:
        job_370()


def measure(name_370, data_370, cutoff_370=16, repeats_370=3, deep_370=False):
    """Returns (status, seconds). status is 'ok', 'RecursionError' or 'timeout'."""
    queue_370 = mp.Queue()
    proc_370 = mp.Process(target=_worker, args=(name_370, data_370, cutoff_370,
                                                repeats_370, deep_370, queue_370))
    proc_370.start()
    proc_370.join(LIMIT_370)
    if proc_370.is_alive():
        proc_370.terminate()
        proc_370.join()
        return ("timeout", None)
    if queue_370.empty():
        return ("crash", None)
    return queue_370.get()


def fmt(result_370):
    status_370, sec_370 = result_370
    if status_370 == "ok":
        return f"{sec_370:.6f}"
    return {"RecursionError": "RecursionError", "timeout": "> 60 s", "crash": "crash"}[status_370]


def main_timing():
    algos_370 = ["basic", "improved", "sorted()"]
    results_370 = {}
    for kind_370 in TYPES_370:
        rows_370 = []
        stopped_370 = {a: None for a in algos_370}
        for n_370 in SIZES_370:
            data_370 = make_data(kind_370, n_370)
            row_370 = [n_370]
            for algo_370 in algos_370:
                if stopped_370[algo_370] == "timeout":
                    res_370 = ("timeout", None)       # bigger n will also be too slow
                else:
                    res_370 = measure(algo_370, data_370, BEST_CUTOFF_370)
                    if res_370[0] == "timeout":
                        stopped_370[algo_370] = "timeout"
                row_370.append(res_370)
            rows_370.append(row_370)
            print(kind_370, n_370, *[fmt(r) for r in row_370[1:]], flush=True)
        results_370[kind_370] = rows_370
        with open(f"timing_{kind_370}.csv", "w", newline="") as f_370:
            w_370 = csv.writer(f_370)
            w_370.writerow(["n", "basic_s", "improved_s", "sorted_s"])
            for r_370 in rows_370:
                w_370.writerow([r_370[0]] + [fmt(x) for x in r_370[1:]])

    # graph: one panel per input type
    fig_370, axes_370 = plt.subplots(1, 3, figsize=(15, 4.8), sharey=True)
    styles_370 = {"basic": ("o-", "#c0392b"), "improved": ("s-", "#1f6fb2"),
                  "sorted()": ("^-", "#2e8b57")}
    for ax_370, kind_370 in zip(axes_370, TYPES_370):
        rows_370 = results_370[kind_370]
        for k_370, algo_370 in enumerate(algos_370):
            pts_370 = [(r[0], r[k_370 + 1][1]) for r in rows_370 if r[k_370 + 1][0] == "ok"]
            mk_370, col_370 = styles_370[algo_370]
            if pts_370:
                ax_370.loglog([p[0] for p in pts_370], [p[1] for p in pts_370],
                              mk_370, color=col_370, label=algo_370)
            bad_370 = [r[0] for r in rows_370 if r[k_370 + 1][0] != "ok"]
            if bad_370:
                ax_370.scatter(bad_370, [LIMIT_370] * len(bad_370), marker="x", s=70,
                               color=col_370,
                               label=f"{algo_370}: RecursionError / timeout")
        ax_370.set_title(f"Input: {kind_370}")
        ax_370.set_xlabel("n (log scale)")
        ax_370.grid(True, which="both", alpha=0.3)
        ax_370.legend(fontsize=8)
    axes_370[0].set_ylabel("Time in seconds (log scale)")
    fig_370.suptitle("Quicksort running time by input type (x = failed, drawn at 60 s)")
    fig_370.tight_layout()
    fig_370.savefig("timing_graph.png", dpi=150)


def main_deep():
    rows_370 = []
    for n_370 in [1000, 2000, 4000, 8000, 16000, 32000]:
        res_370 = measure("basic", make_data("sorted", n_370), repeats_370=1, deep_370=True)
        rows_370.append((n_370, res_370))
        print("deep sorted", n_370, fmt(res_370), flush=True)
        if res_370[0] != "ok":
            break
    with open("basic_sorted_deep.csv", "w", newline="") as f_370:
        w_370 = csv.writer(f_370)
        w_370.writerow(["n", "basic_sorted_s_raised_limit"])
        for n_370, r_370 in rows_370:
            w_370.writerow([n_370, fmt(r_370)])
    ok_370 = [(n, r[1]) for n, r in rows_370 if r[0] == "ok"]
    fig_370, ax_370 = plt.subplots(figsize=(7.5, 5))
    ax_370.loglog([p[0] for p in ok_370], [p[1] for p in ok_370], "o-", color="#c0392b",
                  label="quicksort_basic on sorted input (measured)")
    ref_370 = [ok_370[0][1] * (n / ok_370[0][0]) ** 2 for n, _ in ok_370]
    ax_370.loglog([p[0] for p in ok_370], ref_370, "--", color="grey", label="n² reference")
    ax_370.set_xlabel("n (log scale)")
    ax_370.set_ylabel("Time in seconds (log scale)")
    ax_370.set_title("Basic quicksort on sorted data: T(n) = T(n-1) + Θ(n)")
    ax_370.grid(True, which="both", alpha=0.3)
    ax_370.legend()
    fig_370.tight_layout()
    fig_370.savefig("basic_sorted_quadratic.png", dpi=150)


def main_cutoff():
    data_370 = make_data("random", 100_000, seed_370=2240370)
    rows_370 = []
    for cutoff_370 in [1, 4, 8, 16, 32, 64]:
        res_370 = measure("improved", data_370, cutoff_370, repeats_370=5)
        rows_370.append((cutoff_370, res_370[1]))
        print("cutoff", cutoff_370, fmt(res_370), flush=True)
    with open("cutoff_results.csv", "w", newline="") as f_370:
        w_370 = csv.writer(f_370)
        w_370.writerow(["cutoff", "seconds"])
        for c_370, s_370 in rows_370:
            w_370.writerow([c_370, f"{s_370:.4f}"])
    best_370 = min(rows_370, key=lambda r: r[1])
    print("best cutoff:", best_370[0])
    fig_370, ax_370 = plt.subplots(figsize=(7.5, 5))
    labels_370 = [str(r[0]) for r in rows_370]
    bars_370 = ax_370.bar(labels_370, [r[1] for r in rows_370],
                          color=["#2e8b57" if r is best_370 else "#1f6fb2" for r in rows_370])
    for b_370, r_370 in zip(bars_370, rows_370):
        ax_370.text(b_370.get_x() + b_370.get_width() / 2, b_370.get_height(),
                    f"{r_370[1]:.3f}", ha="center", va="bottom", fontsize=9)
    ax_370.set_xlabel("cutoff (insertion sort used for parts of size ≤ cutoff)")
    ax_370.set_ylabel("Time in seconds")
    ax_370.set_title("quicksort_improved on 100,000 random values (best cutoff in green)")
    ax_370.grid(True, axis="y", alpha=0.3)
    fig_370.tight_layout()
    fig_370.savefig("cutoff_graph.png", dpi=150)


def main_builtin():
    rows_370 = []
    for kind_370 in TYPES_370:
        data_370 = make_data(kind_370, 100_000, seed_370=2240370)
        imp_370 = measure("improved", data_370, BEST_CUTOFF_370, repeats_370=5)
        srt_370 = measure("sorted()", data_370, repeats_370=5)
        rows_370.append((kind_370, imp_370[1], srt_370[1]))
        print("builtin", kind_370, fmt(imp_370), fmt(srt_370),
              f"ratio {imp_370[1] / srt_370[1]:.1f}", flush=True)
    with open("builtin_results.csv", "w", newline="") as f_370:
        w_370 = csv.writer(f_370)
        w_370.writerow(["input", "improved_s", "sorted_s", "improved_over_sorted"])
        for k_370, i_370, s_370 in rows_370:
            w_370.writerow([k_370, f"{i_370:.4f}", f"{s_370:.4f}", f"{i_370 / s_370:.1f}"])


class _CountedInt(int):
    """An int that counts how many times it is compared."""
    count_370 = 0

    def __lt__(self, other_370):
        _CountedInt.count_370 += 1
        return int.__lt__(self, other_370)

    def __gt__(self, other_370):
        _CountedInt.count_370 += 1
        return int.__gt__(self, other_370)


def main_compare():
    """Count comparisons: separates the algorithm's work from Python's speed."""
    data_370 = make_data("random", 100_000, seed_370=2240370)
    random.seed(370)
    a_370 = [_CountedInt(x) for x in data_370]
    _CountedInt.count_370 = 0
    quicksort_improved(a_370, cutoff=BEST_CUTOFF_370)
    improved_370 = _CountedInt.count_370
    b_370 = [_CountedInt(x) for x in data_370]
    _CountedInt.count_370 = 0
    sorted(b_370)
    builtin_370 = _CountedInt.count_370
    print(f"comparisons improved : {improved_370}")
    print(f"comparisons sorted() : {builtin_370}")
    print(f"ratio                : {improved_370 / builtin_370:.2f}")


if __name__ == "__main__":
    part_370 = sys.argv[1] if len(sys.argv) > 1 else "main"
    {"main": main_timing, "deep": main_deep, "cutoff": main_cutoff,
     "builtin": main_builtin, "compare": main_compare}[part_370]()
