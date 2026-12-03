"""
CSF302 Lab 6 - Q2: Matrix Chain Multiplication
Student: Wangchuk Gyeltshen (02240370)

Matrix A_i has size dims[i-1] x dims[i], for i = 1..n.
"""
import random

STUDENT_ID_370 = "02240370"


# ---------------------------------------------------------------
# Q2.1 Bottom-up DP
# ---------------------------------------------------------------
def matrix_chain_order_370(dims_370):
    """m[i][j] = min scalar multiplications for A_i..A_j,
    s[i][j] = the split k that gives it. Theta(n^3) time."""
    n_370 = len(dims_370) - 1
    m_370 = [[0] * (n_370 + 1) for _ in range(n_370 + 1)]
    s_370 = [[0] * (n_370 + 1) for _ in range(n_370 + 1)]
    for length_370 in range(2, n_370 + 1):              # chain length
        for i_370 in range(1, n_370 - length_370 + 2):
            j_370 = i_370 + length_370 - 1
            m_370[i_370][j_370] = float("inf")
            for k_370 in range(i_370, j_370):
                cost_370 = (m_370[i_370][k_370] + m_370[k_370 + 1][j_370]
                            + dims_370[i_370 - 1] * dims_370[k_370] * dims_370[j_370])
                if cost_370 < m_370[i_370][j_370]:      # strict <: smallest k kept
                    m_370[i_370][j_370] = cost_370
                    s_370[i_370][j_370] = k_370
    return m_370, s_370


# ---------------------------------------------------------------
# Q2.2 Optimal parenthesisation
# ---------------------------------------------------------------
def parenthesize_370(s_370, i_370, j_370):
    if i_370 == j_370:
        return f"A{i_370}"
    k_370 = s_370[i_370][j_370]
    return ("(" + parenthesize_370(s_370, i_370, k_370)
            + parenthesize_370(s_370, k_370 + 1, j_370) + ")")


# ---------------------------------------------------------------
# Q2.3 Brute-force recursive search (no memo, tries every split)
# ---------------------------------------------------------------
def brute_force_chain_370(dims_370, i_370, j_370, counter_370):
    """Returns (min cost, parenthesisation) by trying every k at every level,
    which means trying every possible parenthesisation."""
    counter_370[0] += 1                          # counts recursive calls
    if i_370 == j_370:
        return 0, f"A{i_370}"
    best_370 = (float("inf"), "")
    for k_370 in range(i_370, j_370):
        left_cost_370, left_str_370 = brute_force_chain_370(dims_370, i_370, k_370,
                                                            counter_370)
        right_cost_370, right_str_370 = brute_force_chain_370(dims_370, k_370 + 1, j_370,
                                                              counter_370)
        cost_370 = (left_cost_370 + right_cost_370
                    + dims_370[i_370 - 1] * dims_370[k_370] * dims_370[j_370])
        if cost_370 < best_370[0]:
            best_370 = (cost_370, "(" + left_str_370 + right_str_370 + ")")
    return best_370


def count_parenthesisations_370(n_370):
    """Catalan number C(n-1): number of ways to fully bracket n matrices."""
    p_370 = [0] * (n_370 + 1)
    p_370[1] = 1
    for size_370 in range(2, n_370 + 1):
        p_370[size_370] = sum(p_370[k] * p_370[size_370 - k] for k in range(1, size_370))
    return p_370[n_370]


def left_to_right_cost_370(dims_370):
    """Cost of ((((A1A2)A3)A4)...): the running result is dims[0] x dims[i]."""
    return sum(dims_370[0] * dims_370[i_370] * dims_370[i_370 + 1]
               for i_370 in range(1, len(dims_370) - 1))


def left_to_right_string_370(n_370):
    text_370 = "A1"
    for i_370 in range(2, n_370 + 1):
        text_370 = f"({text_370}A{i_370})"
    return text_370


# ---------------------------------------------------------------
# Printing helpers
# ---------------------------------------------------------------
def print_tables_370(dims_370, m_370, s_370):
    n_370 = len(dims_370) - 1
    print("  m[i][j] (minimum cost, i = row, j = column):")
    print("       " + "".join(f"{j:>8}" for j in range(1, n_370 + 1)))
    for i_370 in range(1, n_370 + 1):
        cells_370 = "".join(f"{m_370[i_370][j]:>8}" if j >= i_370 else f"{'':>8}"
                            for j in range(1, n_370 + 1))
        print(f"  {i_370:>4} {cells_370}")
    print("  s[i][j] (best split k):")
    print("       " + "".join(f"{j:>4}" for j in range(2, n_370 + 1)))
    for i_370 in range(1, n_370):
        cells_370 = "".join(f"{s_370[i_370][j]:>4}" if j > i_370 else f"{'':>4}"
                            for j in range(2, n_370 + 1))
        print(f"  {i_370:>4} {cells_370}")


def solve_and_report_370(label_370, dims_370, show_tables_370=False):
    n_370 = len(dims_370) - 1
    m_370, s_370 = matrix_chain_order_370(dims_370)
    dp_cost_370 = m_370[1][n_370]
    dp_paren_370 = parenthesize_370(s_370, 1, n_370)
    counter_370 = [0]
    bf_cost_370, bf_paren_370 = brute_force_chain_370(dims_370, 1, n_370, counter_370)
    ltr_cost_370 = left_to_right_cost_370(dims_370)

    print(f"{label_370}: dims = {dims_370}  ({n_370} matrices)")
    if show_tables_370:
        print_tables_370(dims_370, m_370, s_370)
    print(f"  DP optimal cost      : {dp_cost_370:,}   {dp_paren_370}")
    print(f"  Brute-force cost     : {bf_cost_370:,}   {bf_paren_370}  "
          f"({counter_370[0]:,} recursive calls, "
          f"{count_parenthesisations_370(n_370):,} possible orders)")
    print(f"  Left-to-right cost   : {ltr_cost_370:,}   {left_to_right_string_370(n_370)}")
    print(f"  DP = brute force     : {'YES' if dp_cost_370 == bf_cost_370 else 'NO'}")
    print(f"  Left-to-right / best : {ltr_cost_370 / dp_cost_370:.2f}x\n")
    return [label_370, n_370, dp_cost_370, bf_cost_370, ltr_cost_370, dp_paren_370]


if __name__ == "__main__":
    print(f"CSF302 Lab 6 Q2 - Student {STUDENT_ID_370}\n")
    print("=" * 78)
    print("Q2 Matrix chain: DP vs brute force vs left-to-right")
    print("=" * 78)
    results_370 = [
        solve_and_report_370("Test 1 (CLRS)", [30, 35, 15, 5, 10, 20, 25], True),
        solve_and_report_370("Test 2", [5, 4, 6, 2, 7], True),
    ]
    random.seed(370)
    # five random chains with 4, 5, 6, 7 and 8 matrices (brute force up to 8)
    for t_370, n_mats_370 in enumerate([4, 5, 6, 7, 8], start=1):
        dims_370 = [random.randint(2, 50) for _ in range(n_mats_370 + 1)]
        results_370.append(solve_and_report_370(f"Random {t_370}", dims_370))

    print("=" * 78)
    print("Summary")
    print("=" * 78)
    print(f"{'chain':<14} {'n':>2} | {'DP':>9} {'brute':>9} {'left-right':>11} | "
          f"{'saving':>7} | parenthesisation")
    for label_370, n_370, dp_370, bf_370, ltr_370, paren_370 in results_370:
        saving_370 = 1 - dp_370 / ltr_370
        print(f"{label_370:<14} {n_370:>2} | {dp_370:>9,} {bf_370:>9,} {ltr_370:>11,} | "
              f"{saving_370:>6.1%} | {paren_370}")
