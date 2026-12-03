"""
CSF302 Lab 4 - Part B: Efficient Matrix Modular Exponentiation
Student: Wangchuk Gyeltshen (02240370)
"""
import csv
import random
import sys
import time

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

STUDENT_ID_370 = "02240370"
MOD_370 = 1_000_000_007          # 10^9 + 7


def check_square_370(A_370):
    d_370 = len(A_370)
    if d_370 == 0 or any(len(row_370) != d_370 for row_370 in A_370):
        raise ValueError("matrix must be square and non-empty")
    return d_370


# ---------------------------------------------------------------
# B1. Multiply two square matrices, reducing each element mod m
# ---------------------------------------------------------------
def mat_mult_mod_370(X_370, Y_370, m_370):
    """(X * Y) mod m for two d x d matrices. O(d^3)."""
    d_370 = len(X_370)
    Z_370 = [[0] * d_370 for _ in range(d_370)]
    for i_370 in range(d_370):
        row_x_370 = X_370[i_370]
        for j_370 in range(d_370):
            total_370 = 0
            for k_370 in range(d_370):
                total_370 += row_x_370[k_370] * Y_370[k_370][j_370]
            Z_370[i_370][j_370] = total_370 % m_370
    return Z_370


# ---------------------------------------------------------------
# B2. Identity matrix of a given dimension
# ---------------------------------------------------------------
def identity_matrix_370(d_370):
    return [[1 if i_370 == j_370 else 0 for j_370 in range(d_370)]
            for i_370 in range(d_370)]


def reduce_matrix_370(A_370, m_370):
    return [[x_370 % m_370 for x_370 in row_370] for row_370 in A_370]


# ---------------------------------------------------------------
# B3. Naive matrix exponentiation (repeated multiplication)
# ---------------------------------------------------------------
def naive_matrix_pow_370(A_370, n_370, m_370):
    """A^n mod m using n multiplications. O(n * d^3)."""
    d_370 = check_square_370(A_370)
    if n_370 < 0:
        raise ValueError("exponent must be non-negative")
    if m_370 < 1:
        raise ValueError("modulus must be >= 1")
    A_red_370 = reduce_matrix_370(A_370, m_370)
    result_370 = reduce_matrix_370(identity_matrix_370(d_370), m_370)  # A^0 = I
    for _ in range(n_370):
        result_370 = mat_mult_mod_370(result_370, A_red_370, m_370)
    return result_370


# ---------------------------------------------------------------
# B4. Binary matrix exponentiation (repeated squaring)
# ---------------------------------------------------------------
def binary_matrix_pow_370(A_370, n_370, m_370):
    """A^n mod m using O(log n) multiplications. O(d^3 log n)."""
    d_370 = check_square_370(A_370)
    if n_370 < 0:
        raise ValueError("exponent must be non-negative")
    if m_370 < 1:
        raise ValueError("modulus must be >= 1")
    base_370 = reduce_matrix_370(A_370, m_370)
    result_370 = reduce_matrix_370(identity_matrix_370(d_370), m_370)  # start at I, not A
    while n_370:
        if n_370 & 1:
            result_370 = mat_mult_mod_370(result_370, base_370, m_370)
        base_370 = mat_mult_mod_370(base_370, base_370, m_370)
        n_370 >>= 1
    return result_370


def print_matrix_370(M_370, indent_370="    "):
    for row_370 in M_370:
        print(indent_370 + " ".join(f"{x_370:>6}" for x_370 in row_370))


# ---------------------------------------------------------------
# B5. Compare naive and binary for different matrices / n / m
# ---------------------------------------------------------------
def compare_outputs_370():
    print("=" * 78)
    print("B5. Naive vs binary matrix exponentiation")
    print("=" * 78)
    random.seed(370)
    cases_370 = [
        ("Fibonacci Q", [[1, 1], [1, 0]], 10, 1000),
        ("Identity 3x3", identity_matrix_370(3), 25, 97),
        ("2x2 negatives", [[2, -1], [3, 4]], 7, 13),
        ("3x3 any, n = 0", [[1, 2, 3], [4, 5, 6], [7, 8, 9]], 0, 50),
        ("3x3 Tribonacci", [[1, 1, 1], [1, 0, 0], [0, 1, 0]], 20, 10**9),
        ("2x2, m = 1", [[5, 6], [7, 8]], 4, 1),
    ]
    for d_370 in (4, 5):
        rand_370 = [[random.randint(0, 99) for _ in range(d_370)]
                    for _ in range(d_370)]
        cases_370.append((f"random {d_370}x{d_370}", rand_370,
                          random.randint(30, 200), MOD_370))

    all_ok_370 = True
    for name_370, A_370, n_370, m_370 in cases_370:
        naive_370 = naive_matrix_pow_370(A_370, n_370, m_370)
        binary_370 = binary_matrix_pow_370(A_370, n_370, m_370)
        ok_370 = naive_370 == binary_370
        all_ok_370 &= ok_370
        print(f"{name_370:<16} n = {n_370:<4} m = {m_370:<11} match: "
              f"{'YES' if ok_370 else 'NO'}")
        if len(A_370) <= 3:
            print_matrix_370(binary_370)
    print(f"\nAll results match: {all_ok_370}\n")


# ---------------------------------------------------------------
# B6. nth Fibonacci number mod m
# ---------------------------------------------------------------
def fibonacci_mod_370(n_370, m_370):
    """F(n) mod m using Q^n = [[F(n+1), F(n)], [F(n), F(n-1)]]."""
    if n_370 < 0:
        raise ValueError("n must be non-negative")
    Q_370 = [[1, 1], [1, 0]]
    return binary_matrix_pow_370(Q_370, n_370, m_370)[0][1]


def fibonacci_iterative_370(n_370, m_370):
    """Plain loop, used only to check the matrix answer."""
    a_370, b_370 = 0, 1
    for _ in range(n_370):
        a_370, b_370 = b_370, (a_370 + b_370) % m_370
    return a_370 % m_370


def fibonacci_demo_370():
    print("=" * 78)
    print("B6. Fibonacci F(n) mod m via matrix exponentiation")
    print("=" * 78)
    print(f"{'n':>6} {'m':>11} | {'matrix':>11} {'iterative':>11} | match")
    for n_370, m_370 in [(0, 1000), (1, 1000), (2, 1000), (10, 1000),
                         (50, 10**9 + 7), (100, 10**9 + 7), (1000, 1000),
                         (5000, 10**9 + 7)]:
        f_mat_370 = fibonacci_mod_370(n_370, m_370)
        f_it_370 = fibonacci_iterative_370(n_370, m_370)
        print(f"{n_370:>6} {m_370:>11} | {f_mat_370:>11} {f_it_370:>11} | "
              f"{'YES' if f_mat_370 == f_it_370 else 'NO'}")
    print()


# ---------------------------------------------------------------
# B7. F(10^18) mod (10^9 + 7)
# ---------------------------------------------------------------
def huge_fibonacci_370():
    print("=" * 78)
    print("B7. F(10^18) mod (10^9 + 7)")
    print("=" * 78)
    n_370 = 10 ** 18
    start_370 = time.perf_counter()
    answer_370 = fibonacci_mod_370(n_370, MOD_370)
    elapsed_370 = time.perf_counter() - start_370
    print(f"n = 10^18 has {n_370.bit_length()} bits, "
          f"{bin(n_370).count('1')} of them are 1")
    print(f"F(10^18) mod (10^9 + 7) = {answer_370}")
    print(f"Time taken: {elapsed_370 * 1000:.3f} ms\n")


# ---------------------------------------------------------------
# B8. Walks of exactly k edges in a directed graph
# ---------------------------------------------------------------
def count_walks_370(adj_370, u_370, v_370, k_370, m_370):
    """Number of walks of length k from u to v = (A^k)[u][v] mod m."""
    return binary_matrix_pow_370(adj_370, k_370, m_370)[u_370][v_370]


def count_walks_brute_370(adj_370, u_370, v_370, k_370):
    """Check by trying every walk (only for small k)."""
    if k_370 == 0:
        return 1 if u_370 == v_370 else 0
    total_370 = 0
    for w_370 in range(len(adj_370)):
        if adj_370[u_370][w_370]:
            total_370 += adj_370[u_370][w_370] * count_walks_brute_370(
                adj_370, w_370, v_370, k_370 - 1)
    return total_370


def walks_demo_370():
    print("=" * 78)
    print("B8. Counting walks in a directed graph")
    print("=" * 78)
    # Directed graph: 0->1, 0->2, 1->2, 2->0, 2->3, 3->1
    edges_370 = [(0, 1), (0, 2), (1, 2), (2, 0), (2, 3), (3, 1)]
    adj_370 = [[0] * 4 for _ in range(4)]
    for a_370, b_370 in edges_370:
        adj_370[a_370][b_370] = 1
    print("Edges:", ", ".join(f"{a}->{b}" for a, b in edges_370))
    print("Adjacency matrix A:")
    print_matrix_370(adj_370)
    print("A^3 (walks of exactly 3 edges between every pair):")
    print_matrix_370(binary_matrix_pow_370(adj_370, 3, MOD_370))

    print(f"\n{'from':>4} {'to':>3} {'k':>4} | {'matrix':>11} {'brute force':>12} | match")
    for u_370, v_370, k_370 in [(0, 0, 3), (0, 3, 2), (1, 0, 2), (3, 3, 4),
                                (0, 2, 5), (2, 1, 8), (0, 0, 12)]:
        mat_370 = count_walks_370(adj_370, u_370, v_370, k_370, MOD_370)
        bf_370 = count_walks_brute_370(adj_370, u_370, v_370, k_370)
        print(f"{u_370:>4} {v_370:>3} {k_370:>4} | {mat_370:>11} {bf_370:>12} | "
              f"{'YES' if mat_370 == bf_370 % MOD_370 else 'NO'}")
    big_370 = count_walks_370(adj_370, 0, 3, 10**15, MOD_370)
    print(f"\nWalks 0 -> 3 with k = 10^15 edges, mod 10^9+7: {big_370}\n")


# ---------------------------------------------------------------
# B9. Benchmark naive vs binary, d = 2..32, n = 2^4..2^12
# ---------------------------------------------------------------
def benchmark_370(dims_370, exps_370):
    print("=" * 78)
    print("B9. Benchmark (time in seconds), m = 10^9 + 7")
    print("=" * 78)
    random.seed(370)
    rows_370 = []
    print(f"{'d':>3} {'n':>6} | {'naive (s)':>11} {'binary (s)':>11} | {'speedup':>9}")
    for d_370 in dims_370:
        A_370 = [[random.randint(0, MOD_370 - 1) for _ in range(d_370)]
                 for _ in range(d_370)]
        for p_370 in exps_370:
            n_370 = 2 ** p_370
            t0_370 = time.perf_counter()
            naive_370 = naive_matrix_pow_370(A_370, n_370, MOD_370)
            t_naive_370 = time.perf_counter() - t0_370
            t0_370 = time.perf_counter()
            binary_370 = binary_matrix_pow_370(A_370, n_370, MOD_370)
            t_bin_370 = time.perf_counter() - t0_370
            assert naive_370 == binary_370
            rows_370.append([d_370, n_370, t_naive_370, t_bin_370,
                             t_naive_370 / t_bin_370])
            print(f"{d_370:>3} {n_370:>6} | {t_naive_370:>11.4f} "
                  f"{t_bin_370:>11.6f} | {t_naive_370 / t_bin_370:>8.0f}x",
                  flush=True)

    with open("matrix_benchmark_370.csv", "w", newline="") as f_370:
        w_370 = csv.writer(f_370)
        w_370.writerow(["d", "n", "naive_s", "binary_s", "speedup"])
        w_370.writerows(rows_370)

    fig_370, (ax1_370, ax2_370) = plt.subplots(1, 2, figsize=(13, 5))
    for d_370 in dims_370:
        sub_370 = [r for r in rows_370 if r[0] == d_370]
        ns_370 = [r[1] for r in sub_370]
        ax1_370.loglog(ns_370, [r[2] for r in sub_370], "o-", label=f"naive d={d_370}")
        ax2_370.loglog(ns_370, [r[3] for r in sub_370], "s-", label=f"binary d={d_370}")
    for ax_370, title_370 in ((ax1_370, "Naive  O(n d^3)"),
                              (ax2_370, "Binary  O(d^3 log n)")):
        ax_370.set_xscale("log", base=2)
        ax_370.set_xlabel("Exponent n")
        ax_370.set_ylabel("Time (seconds)")
        ax_370.set_title(title_370)
        ax_370.grid(True, which="both", alpha=0.3)
        ax_370.legend(fontsize=8)
    fig_370.suptitle(f"Matrix Exponentiation Benchmark ({STUDENT_ID_370})")
    fig_370.tight_layout()
    fig_370.savefig("matrix_benchmark_370.png", dpi=150)
    print("\nSaved matrix_benchmark_370.csv and matrix_benchmark_370.png\n")


if __name__ == "__main__":
    print(f"CSF302 Lab 4 Part B - Student {STUDENT_ID_370}\n")
    # Run "python matrix-exponentiation.py quick" to skip the slow d = 32 runs
    quick_370 = len(sys.argv) > 1 and sys.argv[1] == "quick"
    compare_outputs_370()
    fibonacci_demo_370()
    huge_fibonacci_370()
    walks_demo_370()
    dims_370 = [2, 4, 8, 16] if quick_370 else [2, 4, 8, 16, 32]
    benchmark_370(dims_370, range(4, 13))
