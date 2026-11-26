"""
CSF302 Assignment 2 - Part C
Student: Wangchuk Gyeltshen (02240370)
Times closest_pair_brute and closest_pair, draws a log-log graph,
and finds the crossover point.  Run with:  python timing.py   (or: python timing.py timing / crossover)
Outputs: timing_results.csv, loglog_graph.png,
         crossover_results.csv, crossover_graph.png
"""

import csv
import math
import multiprocessing as mp
import random
import time
import timeit

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from closest import closest_pair, closest_pair_brute

LIMIT_370 = 60.0           # stop brute force after 60 seconds
SIZES_370 = [1000 * 2 ** k for k in range(7)]   # 1,000 ... 64,000


def make_points(n_370, seed_370):
    rng_370 = random.Random(seed_370)
    return [(rng_370.uniform(0, 1e6), rng_370.uniform(0, 1e6)) for _ in range(n_370)]


def _brute_worker(points_370, queue_370):
    start_370 = time.perf_counter()
    closest_pair_brute(points_370)
    queue_370.put(time.perf_counter() - start_370)


def time_brute(points_370):
    """Run brute force in a separate process and kill it after LIMIT_370 s."""
    queue_370 = mp.Queue()
    proc_370 = mp.Process(target=_brute_worker, args=(points_370, queue_370))
    proc_370.start()
    proc_370.join(LIMIT_370)
    if proc_370.is_alive():
        proc_370.terminate()
        proc_370.join()
        return None        # took longer than 60 s
    return queue_370.get()


def time_dc(points_370):
    start_370 = time.perf_counter()
    closest_pair(points_370)
    return time.perf_counter() - start_370


def main_timing():
    rows_370 = []
    brute_stopped_370 = False
    for n_370 in SIZES_370:
        points_370 = make_points(n_370, 370 + n_370)
        dc_370 = min(time_dc(points_370) for _ in range(3))
        if brute_stopped_370:
            brute_370 = None
        else:
            brute_370 = time_brute(points_370)
            if brute_370 is None:
                brute_stopped_370 = True
        rows_370.append((n_370, brute_370, dc_370))
        b_text_370 = f"{brute_370:.3f}" if brute_370 is not None else "> 60 (stopped)"
        print(f"n = {n_370:6d}   brute = {b_text_370:>15s} s   d&c = {dc_370:.4f} s", flush=True)

    with open("timing_results.csv", "w", newline="") as f_370:
        w_370 = csv.writer(f_370)
        w_370.writerow(["n", "brute_seconds", "dc_seconds"])
        for n_370, b_370, d_370 in rows_370:
            w_370.writerow([n_370, "" if b_370 is None else f"{b_370:.4f}", f"{d_370:.4f}"])

    # log-log graph
    ns_370 = [r[0] for r in rows_370]
    dc_370 = [r[2] for r in rows_370]
    bn_370 = [r[0] for r in rows_370 if r[1] is not None]
    bt_370 = [r[1] for r in rows_370 if r[1] is not None]

    fig_370, ax_370 = plt.subplots(figsize=(8, 5.5))
    ax_370.loglog(bn_370, bt_370, "o-", color="#c0392b", label="Brute force (measured)")
    ax_370.loglog(ns_370, dc_370, "s-", color="#1f6fb2", label="Divide and conquer (measured)")
    # reference lines anchored at n = 1000
    ref_n2_370 = [bt_370[0] * (n / ns_370[0]) ** 2 for n in ns_370]
    ref_nlogn_370 = [dc_370[0] * (n * math.log2(n)) / (ns_370[0] * math.log2(ns_370[0]))
                     for n in ns_370]
    ax_370.loglog(ns_370, ref_n2_370, "--", color="#c0392b", alpha=0.45, label="n² reference")
    ax_370.loglog(ns_370, ref_nlogn_370, "--", color="#1f6fb2", alpha=0.45,
                  label="n log n reference")
    ax_370.axhline(LIMIT_370, color="grey", linestyle=":", label="60 s limit")
    ax_370.set_xlabel("Number of points n (log scale)")
    ax_370.set_ylabel("Running time in seconds (log scale)")
    ax_370.set_title("Closest pair: brute force vs divide and conquer")
    ax_370.grid(True, which="both", alpha=0.3)
    ax_370.legend()
    fig_370.tight_layout()
    fig_370.savefig("loglog_graph.png", dpi=150)
    return rows_370


def best_time(func_370, points_370, repeats_370=5, target_370=0.01):
    """Best of several runs; each run loops enough times to last ~10 ms,
    because a single call on a few points is too fast to time on its own."""
    timer_370 = timeit.Timer(lambda: func_370(points_370))
    one_370 = timer_370.timeit(number=1)
    loops_370 = max(1, int(target_370 / max(one_370, 1e-7)))
    return min(timer_370.repeat(repeat=repeats_370, number=loops_370)) / loops_370


def main_crossover():
    rows_370 = []
    for n_370 in range(2, 151):
        points_370 = make_points(n_370, 7000 + n_370)
        b_370 = best_time(closest_pair_brute, points_370)
        d_370 = best_time(closest_pair, points_370)
        rows_370.append((n_370, b_370, d_370))

    with open("crossover_results.csv", "w", newline="") as f_370:
        w_370 = csv.writer(f_370)
        w_370.writerow(["n", "brute_microseconds", "dc_microseconds", "faster"])
        for n_370, b_370, d_370 in rows_370:
            w_370.writerow([n_370, f"{b_370 * 1e6:.2f}", f"{d_370 * 1e6:.2f}",
                            "d&c" if d_370 < b_370 else "brute"])

    # first n where d&c is faster
    first_370 = next((r[0] for r in rows_370 if r[2] < r[1]), None)
    # smallest n from which d&c stays faster for every larger n tested
    stable_370 = None
    for k_370 in range(len(rows_370)):
        if all(r[2] < r[1] for r in rows_370[k_370:]):
            stable_370 = rows_370[k_370][0]
            break
    print(f"first n where d&c is faster : {first_370}")
    print(f"d&c faster for every n >=   : {stable_370}")

    fig_370, ax_370 = plt.subplots(figsize=(8, 5.5))
    ax_370.plot([r[0] for r in rows_370], [r[1] * 1e6 for r in rows_370],
                color="#c0392b", label="Brute force")
    ax_370.plot([r[0] for r in rows_370], [r[2] * 1e6 for r in rows_370],
                color="#1f6fb2", label="Divide and conquer")
    if stable_370 is not None:
        ax_370.axvline(stable_370, color="grey", linestyle=":",
                       label=f"crossover n = {stable_370}")
    ax_370.set_xlabel("Number of points n")
    ax_370.set_ylabel("Running time in microseconds")
    ax_370.set_title("Small n: where divide and conquer overtakes brute force")
    ax_370.grid(True, alpha=0.3)
    ax_370.legend()
    fig_370.tight_layout()
    fig_370.savefig("crossover_graph.png", dpi=150)
    return first_370, stable_370


if __name__ == "__main__":
    import sys
    part_370 = sys.argv[1] if len(sys.argv) > 1 else "all"
    if part_370 in ("all", "timing"):
        main_timing()
    if part_370 in ("all", "crossover"):
        main_crossover()
