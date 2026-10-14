"""
Q3: Square Matrix Multiplication (Naive Method)
-------------------------------------------------
Multiplies two n x n matrices where n is a power of 2 (2, 4, 8, 16...).
Matrices can be entered manually or generated randomly.
Counts the number of basic operations (multiplications + additions)
performed, which for the naive method is 2*n^3 (n^3 multiplications
+ n^3 additions), i.e. O(n^3).

Variable names use the last 3 digits of the student number (370).
"""

import random
import time
import matplotlib.pyplot as plt

# ---------------------------------------------------------------------
# Matrix generation / input
# ---------------------------------------------------------------------
def generate_matrix_370(n370, low370=1, high370=20):
    return [[random.randint(low370, high370) for _ in range(n370)] for _ in range(n370)]


def input_matrix_manually_370(n370, label370):
    print(f"\nEnter {label370} row by row ({n370} numbers per row, space-separated):")
    matrix370 = []
    for r370 in range(n370):
        while True:
            raw370 = input(f"Row {r370 + 1}: ").strip().split()
            if len(raw370) != n370:
                print(f"Please enter exactly {n370} numbers.")
                continue
            try:
                matrix370.append([int(x370) for x370 in raw370])
                break
            except ValueError:
                print("Please enter valid integers.")
    return matrix370


def is_power_of_two_370(n370):
    return n370 > 0 and (n370 & (n370 - 1)) == 0


# ---------------------------------------------------------------------
# Naive O(n^3) matrix multiplication with operation counting
# ---------------------------------------------------------------------
def multiply_naive_370(a370, b370):
    n370 = len(a370)
    result370 = [[0] * n370 for _ in range(n370)]
    ops370 = 0

    for i370 in range(n370):
        for j370 in range(n370):
            total370 = 0
            for k370 in range(n370):
                total370 += a370[i370][k370] * b370[k370][j370]   # 1 multiply + 1 add
                ops370 += 2
            result370[i370][j370] = total370

    return result370, ops370


def display_matrix_370(matrix370, label370):
    print(f"\n{label370}:")
    for row370 in matrix370:
        print(row370)


# ---------------------------------------------------------------------
# Empirical time-complexity experiment (O(n^3) growth)
# ---------------------------------------------------------------------
def complexity_experiment_370():
    sizes370 = [2, 4, 8, 16, 32, 64, 128]
    times370 = []
    op_counts370 = []

    print(f"\n{'n':<8}{'Operations':<15}{'Time (s)':<12}")
    print("-" * 35)

    for n370 in sizes370:
        a370 = generate_matrix_370(n370)
        b370 = generate_matrix_370(n370)

        t0370 = time.perf_counter()
        _, ops370 = multiply_naive_370(a370, b370)
        elapsed370 = time.perf_counter() - t0370

        times370.append(elapsed370)
        op_counts370.append(ops370)
        print(f"{n370:<8}{ops370:<15}{elapsed370:<12.6f}")

    plt.figure(figsize=(8, 5))
    plt.plot(sizes370, times370, marker='o')
    plt.xlabel('n (matrix dimension)')
    plt.ylabel('Time taken (seconds)')
    plt.title('Naive Matrix Multiplication — Time Complexity (O(n^3))')
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.tight_layout()
    plt.savefig('matrix_mult_complexity_370.png', dpi=150)
    plt.close()
    print("Graph saved as matrix_mult_complexity_370.png")

    return sizes370, times370, op_counts370


# ---------------------------------------------------------------------
# Driver
# ---------------------------------------------------------------------
def get_valid_size_370():
    try:
        n370 = int(input("Enter matrix dimension n (must be a power of 2, e.g. 2,4,8,16): ").strip())
    except (EOFError, OSError, ValueError):
        print("(No valid interactive input — defaulting to n = 4.)")
        return 4
    while not is_power_of_two_370(n370):
        print("n must be a power of 2. Try again.")
        try:
            n370 = int(input("Enter matrix dimension n: ").strip())
        except (EOFError, OSError, ValueError):
            print("(Defaulting to n = 4.)")
            return 4
    return n370


if __name__ == "__main__":
    n370 = get_valid_size_370()

    try:
        mode370 = input("Generate matrices randomly or enter manually? (r/m): ").strip().lower()
    except (EOFError, OSError):
        mode370 = 'r'

    if mode370 == 'm':
        matrix_a370 = input_matrix_manually_370(n370, "Matrix A")
        matrix_b370 = input_matrix_manually_370(n370, "Matrix B")
    else:
        matrix_a370 = generate_matrix_370(n370)
        matrix_b370 = generate_matrix_370(n370)

    display_matrix_370(matrix_a370, "Matrix A")
    display_matrix_370(matrix_b370, "Matrix B")

    result370, ops370 = multiply_naive_370(matrix_a370, matrix_b370)
    display_matrix_370(result370, "Result (A x B)")
    print(f"\nBasic operation count (multiplications + additions): {ops370}")
    print(f"Theoretical: 2 * n^3 = {2 * n370 ** 3}")

    print("\n" + "=" * 60)
    print("Time-complexity experiment across growing matrix sizes")
    print("=" * 60)
    complexity_experiment_370()

    # ---------------------------------------------------------------
    # Analysis / Conclusion
    # ---------------------------------------------------------------
    # The naive matrix multiplication algorithm performs 3 nested
    # loops over n, giving a time complexity of O(n^3). This matches
    # the measured operation counts above, which equal exactly
    # 2 * n^3 (one multiplication and one addition per inner-loop
    # iteration). The timing graph confirms this cubic growth: doubling
    # n roughly multiplies the runtime by about 8x (2^3), which is the
    # signature of O(n^3) behaviour. For large matrices this becomes
    # expensive quickly, which motivates divide-and-conquer approaches
    # such as Strassen's algorithm (see strassen.py), which reduces
    # the exponent from 3 to about 2.81 by using only 7 multiplications
    # per split instead of 8.