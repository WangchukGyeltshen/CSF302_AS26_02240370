"""
CSF302 Lab 6 - Q3: Longest Common Subsequence
Student: Wangchuk Gyeltshen (02240370)

Usage:
    python lcs.py                          run everything (diff uses the sample files)
    python lcs.py diff old.txt new.txt     only the line-by-line diff of two files
"""
import csv
import random
import sys
import time

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

STUDENT_ID_370 = "02240370"

# Arrows written in plain ASCII so the output also works in a Windows console
DIAG_370, UP_370, LEFT_370 = "\\", "^", "<"


# ---------------------------------------------------------------
# Q3.1 Fill the LCS table bottom-up
# ---------------------------------------------------------------
def lcs_table_370(X_370, Y_370):
    """c[i][j] = length of an LCS of X[:i] and Y[:j]; b[i][j] = arrow used.
    Works for strings or for lists of lines (used by the diff)."""
    m_370, n_370 = len(X_370), len(Y_370)
    c_370 = [[0] * (n_370 + 1) for _ in range(m_370 + 1)]
    b_370 = [[" "] * (n_370 + 1) for _ in range(m_370 + 1)]
    for i_370 in range(1, m_370 + 1):
        for j_370 in range(1, n_370 + 1):
            if X_370[i_370 - 1] == Y_370[j_370 - 1]:
                c_370[i_370][j_370] = c_370[i_370 - 1][j_370 - 1] + 1
                b_370[i_370][j_370] = DIAG_370
            elif c_370[i_370 - 1][j_370] >= c_370[i_370][j_370 - 1]:   # tie -> up
                c_370[i_370][j_370] = c_370[i_370 - 1][j_370]
                b_370[i_370][j_370] = UP_370
            else:
                c_370[i_370][j_370] = c_370[i_370][j_370 - 1]
                b_370[i_370][j_370] = LEFT_370
    return c_370, b_370


def print_table_370(X_370, Y_370, c_370, b_370, path_370):
    """Cells on the traceback path are marked with *."""
    print("        j " + "".join(f"{j:>5}" for j in range(len(Y_370) + 1)))
    print("  i       " + "".join(f"{ch:>5}" for ch in " " + Y_370))
    for i_370 in range(len(X_370) + 1):
        label_370 = X_370[i_370 - 1] if i_370 > 0 else " "
        cells_370 = ""
        for j_370 in range(len(Y_370) + 1):
            mark_370 = "*" if (i_370, j_370) in path_370 else " "
            cells_370 += f"{b_370[i_370][j_370]:>2}{c_370[i_370][j_370]}{mark_370} "
        print(f"{i_370:>3} {label_370:>3}   {cells_370}")


# ---------------------------------------------------------------
# Q3.2 Reconstruct one LCS
# ---------------------------------------------------------------
def reconstruct_lcs_370(X_370, b_370, i_370, j_370):
    """Follow the arrows back from (m, n). Returns (lcs string, cells visited)."""
    chars_370, path_370 = [], set()
    while i_370 > 0 and j_370 > 0:
        path_370.add((i_370, j_370))
        if b_370[i_370][j_370] == DIAG_370:
            chars_370.append(X_370[i_370 - 1])
            i_370 -= 1
            j_370 -= 1
        elif b_370[i_370][j_370] == UP_370:
            i_370 -= 1
        else:
            j_370 -= 1
    return "".join(reversed(chars_370)), path_370


# ---------------------------------------------------------------
# Q3.3 Space-optimised length (two rows)
# ---------------------------------------------------------------
def lcs_length_two_rows_370(X_370, Y_370):
    """Only the previous row is needed to fill the current one.
    The shorter string is used for the row, so space is O(min(m, n))."""
    if len(Y_370) > len(X_370):
        X_370, Y_370 = Y_370, X_370
    previous_370 = [0] * (len(Y_370) + 1)
    for i_370 in range(1, len(X_370) + 1):
        current_370 = [0] * (len(Y_370) + 1)
        for j_370 in range(1, len(Y_370) + 1):
            if X_370[i_370 - 1] == Y_370[j_370 - 1]:
                current_370[j_370] = previous_370[j_370 - 1] + 1
            else:
                current_370[j_370] = max(previous_370[j_370], current_370[j_370 - 1])
        previous_370 = current_370
    return previous_370[-1]


# ---------------------------------------------------------------
# Q3.4 Brute force: try every subsequence of X
# ---------------------------------------------------------------
def is_subsequence_370(sub_370, Y_370):
    """True if sub appears in Y in order (not necessarily next to each other)."""
    pos_370 = 0
    for ch_370 in Y_370:
        if pos_370 < len(sub_370) and sub_370[pos_370] == ch_370:
            pos_370 += 1
    return pos_370 == len(sub_370)


def lcs_brute_force_370(X_370, Y_370):
    """Check all 2^m subsequences of X (each bit of mask = keep that character)."""
    m_370 = len(X_370)
    best_370 = ""
    for mask_370 in range(1 << m_370):
        sub_370 = "".join(X_370[i_370] for i_370 in range(m_370) if mask_370 >> i_370 & 1)
        if len(sub_370) > len(best_370) and is_subsequence_370(sub_370, Y_370):
            best_370 = sub_370
    return best_370


def timing_370():
    print("=" * 78)
    print("Q3.4 DP vs brute force (random strings over A, B, C, D)")
    print("=" * 78)
    random.seed(370)
    rows_370 = []
    print(f"{'len':>4} | {'subsequences':>12} | {'DP (s)':>10} {'brute (s)':>10} | "
          f"{'LCS len':>7} | match")
    for L_370 in range(5, 19):
        X_370 = "".join(random.choice("ABCD") for _ in range(L_370))
        Y_370 = "".join(random.choice("ABCD") for _ in range(L_370))
        t0_370 = time.perf_counter()
        c_370, b_370 = lcs_table_370(X_370, Y_370)
        dp_lcs_370, _ = reconstruct_lcs_370(X_370, b_370, L_370, L_370)
        t_dp_370 = time.perf_counter() - t0_370
        t0_370 = time.perf_counter()
        bf_lcs_370 = lcs_brute_force_370(X_370, Y_370)
        t_bf_370 = time.perf_counter() - t0_370
        ok_370 = (len(dp_lcs_370) == len(bf_lcs_370)
                  == lcs_length_two_rows_370(X_370, Y_370))
        rows_370.append([L_370, t_dp_370, t_bf_370, len(dp_lcs_370)])
        print(f"{L_370:>4} | {2 ** L_370:>12,} | {t_dp_370:>10.6f} {t_bf_370:>10.6f} | "
              f"{len(dp_lcs_370):>7} | {'YES' if ok_370 else 'NO'}", flush=True)

    with open("lcs_timing_370.csv", "w", newline="") as f_370:
        w_370 = csv.writer(f_370)
        w_370.writerow(["length", "dp_s", "brute_s", "lcs_length"])
        w_370.writerows(rows_370)
    ls_370 = [r[0] for r in rows_370]
    plt.figure(figsize=(8, 5))
    plt.semilogy(ls_370, [r[2] for r in rows_370], "o-", label="Brute force  Θ(n·2^m)")
    plt.semilogy(ls_370, [r[1] for r in rows_370], "s-", label="DP table  Θ(mn)")
    plt.xlabel("String length (m = n)")
    plt.ylabel("Time (seconds, log scale)")
    plt.title(f"LCS: dynamic programming vs brute force ({STUDENT_ID_370})")
    plt.xticks(ls_370)
    plt.grid(True, which="both", alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig("lcs_timing_370.png", dpi=150)
    plt.close()
    print("\nSaved lcs_timing_370.csv and lcs_timing_370.png\n")


# ---------------------------------------------------------------
# Q3.5 Line-by-line diff
# ---------------------------------------------------------------
def diff_lines_370(old_lines_370, new_lines_370):
    """Lines in the LCS are unchanged, lines only in old are removed (-),
    lines only in new are added (+). Walks the table back from the end."""
    c_370, _ = lcs_table_370(old_lines_370, new_lines_370)
    i_370, j_370 = len(old_lines_370), len(new_lines_370)
    result_370 = []
    while i_370 > 0 or j_370 > 0:
        if i_370 > 0 and j_370 > 0 and old_lines_370[i_370 - 1] == new_lines_370[j_370 - 1]:
            result_370.append((" ", old_lines_370[i_370 - 1]))
            i_370 -= 1
            j_370 -= 1
        elif j_370 > 0 and (i_370 == 0 or c_370[i_370][j_370 - 1] >= c_370[i_370 - 1][j_370]):
            result_370.append(("+", new_lines_370[j_370 - 1]))
            j_370 -= 1
        else:
            result_370.append(("-", old_lines_370[i_370 - 1]))
            i_370 -= 1
    result_370.reverse()            # built from the end, so flip it
    return result_370, c_370[len(old_lines_370)][len(new_lines_370)]


def diff_files_370(old_path_370, new_path_370):
    print("=" * 78)
    print(f"Q3.5 Diff: {old_path_370} -> {new_path_370}")
    print("=" * 78)
    with open(old_path_370, encoding="utf-8") as f_370:
        old_370 = f_370.read().splitlines()
    with open(new_path_370, encoding="utf-8") as f_370:
        new_370 = f_370.read().splitlines()
    result_370, kept_370 = diff_lines_370(old_370, new_370)
    for sign_370, line_370 in result_370:
        print(f"{sign_370} {line_370}")
    removed_370 = sum(1 for s, _ in result_370 if s == "-")
    added_370 = sum(1 for s, _ in result_370 if s == "+")
    print(f"\n{len(old_370)} old lines, {len(new_370)} new lines: "
          f"{kept_370} unchanged (LCS length), {removed_370} removed, {added_370} added\n")


def clrs_example_370():
    print("=" * 78)
    print("Q3.1 / Q3.2 / Q3.3 LCS of X = ABCBDAB and Y = BDCABA")
    print("=" * 78)
    X_370, Y_370 = "ABCBDAB", "BDCABA"
    c_370, b_370 = lcs_table_370(X_370, Y_370)
    lcs_370, path_370 = reconstruct_lcs_370(X_370, b_370, len(X_370), len(Y_370))
    print(f"Arrows: {DIAG_370} = diagonal (characters match), {UP_370} = up, "
          f"{LEFT_370} = left, * = traceback path\n")
    print_table_370(X_370, Y_370, c_370, b_370, path_370)
    print(f"\nLCS length (full table)  : {c_370[len(X_370)][len(Y_370)]}")
    print(f"One LCS (traceback)      : {lcs_370}")
    print(f"LCS length (two rows)    : {lcs_length_two_rows_370(X_370, Y_370)}")
    print(f"Brute-force LCS length   : {len(lcs_brute_force_370(X_370, Y_370))}\n")


if __name__ == "__main__":
    print(f"CSF302 Lab 6 Q3 - Student {STUDENT_ID_370}\n")
    if len(sys.argv) == 4 and sys.argv[1] == "diff":
        diff_files_370(sys.argv[2], sys.argv[3])
    else:
        clrs_example_370()
        timing_370()
        diff_files_370("notes_v1.txt", "notes_v2.txt")
