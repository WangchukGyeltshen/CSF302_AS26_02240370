import random
import time


def generate_matrix_370(n):
    """Generate an n x n matrix with random integer values."""
    return [[random.randint(0, 9) for _ in range(n)] for _ in range(n)]


def traditional_multiply_370(A, B):
    """Multiply two n x n matrices using the standard triple nested loop. O(n^3)."""
    n = len(A)
    C = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            total = 0
            for k in range(n):
                total += A[i][k] * B[k][j]
            C[i][j] = total
    return C


def add_matrix_370(A, B):
    """Element-wise addition of two matrices of the same size."""
    n = len(A)
    return [[A[i][j] + B[i][j] for j in range(n)] for i in range(n)]


def sub_matrix_370(A, B):
    """Element-wise subtraction of two matrices of the same size."""
    n = len(A)
    return [[A[i][j] - B[i][j] for j in range(n)] for i in range(n)]


def split_matrix_370(M):
    """Split an n x n matrix into four (n/2) x (n/2) quadrants."""
    n = len(M)
    mid = n // 2
    top_left = [row[:mid] for row in M[:mid]]
    top_right = [row[mid:] for row in M[:mid]]
    bottom_left = [row[:mid] for row in M[mid:]]
    bottom_right = [row[mid:] for row in M[mid:]]
    return top_left, top_right, bottom_left, bottom_right


def combine_quadrants_370(C11, C12, C21, C22):
    """Combine four (n/2) x (n/2) quadrants back into one n x n matrix."""
    top = [r1 + r2 for r1, r2 in zip(C11, C12)]
    bottom = [r1 + r2 for r1, r2 in zip(C21, C22)]
    return top + bottom


def strassen_multiply_370(A, B):
    """Multiply two n x n matrices using Strassen's algorithm (n a power of 2)."""
    n = len(A)

    # Base case: 1x1 matrix multiplication
    if n == 1:
        return [[A[0][0] * B[0][0]]]

    A11, A12, A21, A22 = split_matrix_370(A)
    B11, B12, B21, B22 = split_matrix_370(B)

    # 7 recursive multiplications
    M1 = strassen_multiply_370(add_matrix_370(A11, A22), add_matrix_370(B11, B22))
    M2 = strassen_multiply_370(add_matrix_370(A21, A22), B11)
    M3 = strassen_multiply_370(A11, sub_matrix_370(B12, B22))
    M4 = strassen_multiply_370(A22, sub_matrix_370(B21, B11))
    M5 = strassen_multiply_370(add_matrix_370(A11, A12), B22)
    M6 = strassen_multiply_370(sub_matrix_370(A21, A11), add_matrix_370(B11, B12))
    M7 = strassen_multiply_370(sub_matrix_370(A12, A22), add_matrix_370(B21, B22))

    # Combine into result quadrants
    C11 = add_matrix_370(sub_matrix_370(add_matrix_370(M1, M4), M5), M7)
    C12 = add_matrix_370(M3, M5)
    C21 = add_matrix_370(M2, M4)
    C22 = add_matrix_370(sub_matrix_370(add_matrix_370(M1, M3), M2), M6)

    return combine_quadrants_370(C11, C12, C21, C22)


if __name__ == "__main__":
    n = 4
    A = generate_matrix_370(n)
    B = generate_matrix_370(n)

    print("Matrix A:")
    for row in A:
        print(row)

    print("\nMatrix B:")
    for row in B:
        print(row)

    C_trad = traditional_multiply_370(A, B)
    print("\nA x B (Traditional):")
    for row in C_trad:
        print(row)

    C_strassen = strassen_multiply_370(A, B)
    print("\nA x B (Strassen):")
    for row in C_strassen:
        print(row)

    print("\nResults match:", C_trad == C_strassen)

    # --- Performance comparison across sizes ---
    print("\n" + "=" * 60)
    print("Performance comparison (n = matrix size, times in seconds)")
    print("=" * 60)
    print(f"{'n':>6} | {'Traditional':>14} | {'Strassen':>14} | {'Match':>6}")
    print("-" * 60)

    for size in [2, 4, 8, 16, 32, 64, 128]:
        A = generate_matrix_370(size)
        B = generate_matrix_370(size)

        start = time.perf_counter()
        result_trad = traditional_multiply_370(A, B)
        time_trad = time.perf_counter() - start

        start = time.perf_counter()
        result_strassen = strassen_multiply_370(A, B)
        time_strassen = time.perf_counter() - start

        match = result_trad == result_strassen
        print(f"{size:>6} | {time_trad:>14.6f} | {time_strassen:>14.6f} | {str(match):>6}")