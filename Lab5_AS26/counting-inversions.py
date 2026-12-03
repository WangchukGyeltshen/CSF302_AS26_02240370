"""
CSF302 Lab 5 - Q3: Counting Inversions
Student: Wangchuk Gyeltshen (02240370)

Usage:
    python counting-inversions.py           run everything (ends with keyboard input)
    python counting-inversions.py verify    Q3.3 only
    python counting-inversions.py timing    Q3.4 only
    python counting-inversions.py kendall   Q3.5 only (keyboard input)
    python counting-inversions.py plot      redraw the Q3.4 graph from the CSV
"""
import csv
import random
import sys
import time

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

STUDENT_ID_370 = "02240370"
TIME_LIMIT_370 = 60.0        # seconds, Q3.4


# ---------------------------------------------------------------
# Q3.1 Brute force: check every pair (i < j)
# ---------------------------------------------------------------
def brute_force_inversions_370(a_370, time_limit_370=None):
    """Theta(n^2). Returns None if it runs longer than time_limit seconds."""
    start_370 = time.perf_counter()
    n_370 = len(a_370)
    count_370 = 0
    for i_370 in range(n_370):
        if time_limit_370 is not None and \
                time.perf_counter() - start_370 > time_limit_370:
            return None                          # gave up: over the time limit
        ai_370 = a_370[i_370]
        for j_370 in range(i_370 + 1, n_370):
            if ai_370 > a_370[j_370]:
                count_370 += 1
    return count_370


# ---------------------------------------------------------------
# Q3.2 Merge-sort-based count, Theta(n log n)
# ---------------------------------------------------------------
def merge_and_count_370(left_370, right_370):
    merged_370 = []
    i_370 = j_370 = split_370 = 0
    while i_370 < len(left_370) and j_370 < len(right_370):
        if left_370[i_370] <= right_370[j_370]:
            merged_370.append(left_370[i_370])
            i_370 += 1
        else:
            # right[j] is smaller than every element still waiting in left
            merged_370.append(right_370[j_370])
            split_370 += len(left_370) - i_370
            j_370 += 1
    merged_370.extend(left_370[i_370:])
    merged_370.extend(right_370[j_370:])
    return merged_370, split_370


def sort_and_count_370(a_370):
    """Returns (sorted list, inversion count)."""
    if len(a_370) <= 1:
        return list(a_370), 0
    mid_370 = len(a_370) // 2
    left_370, left_inv_370 = sort_and_count_370(a_370[:mid_370])
    right_370, right_inv_370 = sort_and_count_370(a_370[mid_370:])
    merged_370, split_inv_370 = merge_and_count_370(left_370, right_370)
    return merged_370, left_inv_370 + right_inv_370 + split_inv_370


def merge_inversions_370(a_370):
    return sort_and_count_370(a_370)[1]


# ---------------------------------------------------------------
# Q3.3 Verify both agree
# ---------------------------------------------------------------
def verify_370():
    print("=" * 78)
    print("Q3.3 Brute force vs merge sort count on random arrays")
    print("=" * 78)
    random.seed(370)
    fixed_370 = [([], 0), ([1], 0), ([1, 2, 3, 4], 0), ([4, 3, 2, 1], 6),
                 ([2, 4, 1, 3, 5], 3), ([1, 3, 0, 4, 2], 4), ([5, 5, 5], 0)]
    for arr_370, expected_370 in fixed_370:
        b_370 = brute_force_inversions_370(arr_370)
        m_370 = merge_inversions_370(arr_370)
        print(f"{str(arr_370):<18} expected {expected_370}: brute {b_370}, "
              f"merge {m_370} -> {'OK' if b_370 == m_370 == expected_370 else 'FAIL'}")
    print()
    print(f"{'n':>5} | {'brute force':>11} {'merge':>11} | match")
    all_ok_370 = True
    for n_370 in [10, 50, 100, 250, 500, 1000, 1500, 2000]:
        for trial_370 in range(3):
            arr_370 = [random.randint(0, n_370) for _ in range(n_370)]
            b_370 = brute_force_inversions_370(arr_370)
            m_370 = merge_inversions_370(arr_370)
            all_ok_370 &= b_370 == m_370
            if trial_370 == 0:
                print(f"{n_370:>5} | {b_370:>11,} {m_370:>11,} | "
                      f"{'YES' if b_370 == m_370 else 'NO'}")
    print(f"\n24 random arrays (3 per size): all match = {all_ok_370}\n")


# ---------------------------------------------------------------
# Q3.4 Timing
# ---------------------------------------------------------------
def timing_370():
    print("=" * 78)
    print(f"Q3.4 Timing (brute force stops once it passes {TIME_LIMIT_370:.0f} s)")
    print("=" * 78)
    random.seed(370)
    sizes_370 = [1_000, 2_000, 5_000, 10_000, 20_000, 50_000,
                 100_000, 200_000, 500_000, 1_000_000]
    rows_370 = []
    brute_stopped_370 = False
    print(f"{'n':>9} | {'brute (s)':>12} {'merge (s)':>10} | {'inversions':>16}")
    for n_370 in sizes_370:
        arr_370 = [random.randint(0, 10**9) for _ in range(n_370)]
        t0_370 = time.perf_counter()
        m_370 = merge_inversions_370(arr_370)
        t_merge_370 = time.perf_counter() - t0_370

        if brute_stopped_370:
            t_brute_370, brute_text_370 = None, "skipped"
        else:
            t0_370 = time.perf_counter()
            b_370 = brute_force_inversions_370(arr_370, TIME_LIMIT_370)
            t_brute_370 = time.perf_counter() - t0_370
            if b_370 is None:
                brute_stopped_370 = True
                brute_text_370 = f"> {TIME_LIMIT_370:.0f} (stop)"
                t_brute_370 = None
            else:
                assert b_370 == m_370
                brute_text_370 = f"{t_brute_370:.4f}"
        rows_370.append([n_370, t_brute_370, t_merge_370, m_370])
        print(f"{n_370:>9,} | {brute_text_370:>12} {t_merge_370:>10.4f} | "
              f"{m_370:>16,}", flush=True)

    with open("inversions_timing_370.csv", "w", newline="") as f_370:
        w_370 = csv.writer(f_370)
        w_370.writerow(["n", "brute_s", "merge_s", "inversions"])
        for r_370 in rows_370:
            w_370.writerow([r_370[0], "" if r_370[1] is None else r_370[1],
                            r_370[2], r_370[3]])
    plot_timing_370()


def plot_timing_370():
    """Draw the graph from inversions_timing_370.csv."""
    with open("inversions_timing_370.csv") as f_370:
        rows_370 = [[int(r["n"]), float(r["brute_s"]) if r["brute_s"] else None,
                     float(r["merge_s"])] for r in csv.DictReader(f_370)]
    plt.figure(figsize=(8, 5))
    bx_370 = [r[0] for r in rows_370 if r[1] is not None]
    plt.loglog(bx_370, [r[1] for r in rows_370 if r[1] is not None], "o-",
               label="Brute force  Θ(n²)")
    plt.loglog([r[0] for r in rows_370], [r[2] for r in rows_370], "s-",
               label="Merge sort count  Θ(n log n)")
    plt.axhline(TIME_LIMIT_370, color="red", linestyle="--", alpha=0.5,
                label="60 s limit")
    plt.ylim(top=300)                    # keep the 60 s line inside the plot
    plt.xlabel("n")
    plt.ylabel("Time (seconds)")
    plt.title(f"Counting inversions ({STUDENT_ID_370})")
    plt.grid(True, which="both", alpha=0.3)
    plt.legend(loc="upper left")
    plt.tight_layout()
    plt.savefig("inversions_timing_370.png", dpi=150)
    plt.close()
    print("\nSaved inversions_timing_370.csv and inversions_timing_370.png\n")


# ---------------------------------------------------------------
# Q3.5 Kendall tau distance between two users' movie rankings
# ---------------------------------------------------------------
MOVIES_370 = ["Inception", "Titanic", "Avatar", "The Matrix", "Interstellar",
              "Parasite", "Spirited Away", "The Godfather", "Coco", "Up"]


def kendall_tau_distance_370(rank_a_370, rank_b_370):
    """Write ranking A as positions in ranking B, then count inversions."""
    if sorted(rank_a_370) != sorted(rank_b_370):
        raise ValueError("both rankings must contain the same items")
    position_in_b_370 = {item_370: pos_370 for pos_370, item_370 in enumerate(rank_b_370)}
    sequence_370 = [position_in_b_370[item_370] for item_370 in rank_a_370]
    return merge_inversions_370(sequence_370), sequence_370


def read_ranking_370(user_370):
    """Read 10 different movie numbers (1-10), best first."""
    while True:
        line_370 = input(f"{user_370}, enter your ranking (best to worst): ")
        if not sys.stdin.isatty():
            print(line_370)                  # echo when input comes from a file
        parts_370 = line_370.replace(",", " ").split()
        try:
            nums_370 = [int(p_370) for p_370 in parts_370]
        except ValueError:
            print("  Please type numbers only.")
            continue
        if len(nums_370) != 10 or sorted(nums_370) != list(range(1, 11)):
            print("  Please enter each number from 1 to 10 exactly once.")
            continue
        return nums_370


def kendall_demo_370():
    print("=" * 78)
    print("Q3.5 Kendall tau distance between two movie rankings")
    print("=" * 78)
    # check against the worked example in notes 5.7 (distance 4, tau 0.2)
    d_370, seq_370 = kendall_tau_distance_370(list("ABCDE"), list("CAEBD"))
    print(f"Notes example <A,B,C,D,E> vs <C,A,E,B,D>: sequence {seq_370}, "
          f"distance {d_370}, tau {1 - 4 * d_370 / (5 * 4):.1f}\n")

    print("Movies:")
    for i_370, movie_370 in enumerate(MOVIES_370, start=1):
        print(f"  {i_370:>2}. {movie_370}")
    print("Type the 10 movie numbers in order from favourite to least "
          "favourite, separated by spaces.\n")
    user_a_370 = read_ranking_370("User 1")
    user_b_370 = read_ranking_370("User 2")

    n_370 = len(MOVIES_370)
    max_pairs_370 = n_370 * (n_370 - 1) // 2
    distance_370, sequence_370 = kendall_tau_distance_370(user_a_370, user_b_370)
    tau_370 = 1 - 4 * distance_370 / (n_370 * (n_370 - 1))
    similarity_370 = 1 - distance_370 / max_pairs_370

    print("\nUser 1:", ", ".join(MOVIES_370[m - 1] for m in user_a_370))
    print("User 2:", ", ".join(MOVIES_370[m - 1] for m in user_b_370))
    print(f"User 1's list written as positions in User 2's list: {sequence_370}")
    print(f"\nKendall tau distance = {distance_370} out of {max_pairs_370} pairs "
          f"ranked differently")
    print(f"Similarity           = {similarity_370:.1%} of pairs agree")
    print(f"Kendall tau (tau)    = {tau_370:.3f}  (1 = same, -1 = reversed)")

    print("\nPairs the two users disagree on:")
    pos_b_370 = {m: p for p, m in enumerate(user_b_370)}
    for i_370 in range(n_370):
        for j_370 in range(i_370 + 1, n_370):
            x_370, y_370 = user_a_370[i_370], user_a_370[j_370]
            if pos_b_370[x_370] > pos_b_370[y_370]:
                print(f"  User 1 prefers {MOVIES_370[x_370 - 1]} over "
                      f"{MOVIES_370[y_370 - 1]}, User 2 the opposite")


if __name__ == "__main__":
    print(f"CSF302 Lab 5 Q3 - Student {STUDENT_ID_370}\n")
    sys.setrecursionlimit(10_000)
    mode_370 = sys.argv[1] if len(sys.argv) > 1 else "all"
    if mode_370 in ("all", "verify"):
        verify_370()
    if mode_370 in ("all", "timing"):
        timing_370()
    if mode_370 == "plot":               # redraw graph from saved CSV only
        plot_timing_370()
    if mode_370 in ("all", "kendall"):
        kendall_demo_370()
