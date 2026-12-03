"""
CSF302 Lab 4 - Part A: Efficient Modular Exponentiation
Student: Wangchuk Gyeltshen (02240370)
"""
import csv
import random
import time

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

STUDENT_ID_370 = "02240370"


# ---------------------------------------------------------------
# A5. Input validation (shared by every version below)
# ---------------------------------------------------------------
def validate_inputs_370(a_370, b_370, m_370):
    """Check the inputs and return the base reduced modulo m."""
    if m_370 < 1:
        raise ValueError("modulus m must be >= 1")
    if b_370 < 0:
        raise ValueError("exponent b must be non-negative")
    # Python's % always gives a result in [0, m), so this also fixes negative bases
    return a_370 % m_370


# ---------------------------------------------------------------
# A1. Naive modular exponentiation (repeated multiplication)
# ---------------------------------------------------------------
def naive_mod_exp_370(a_370, b_370, m_370):
    """a^b mod m by multiplying b times. Theta(b) multiplications."""
    base_370 = validate_inputs_370(a_370, b_370, m_370)
    result_370 = 1 % m_370          # zero exponent gives 1 mod m
    for _ in range(b_370):
        result_370 = (result_370 * base_370) % m_370
    return result_370


# ---------------------------------------------------------------
# A2. Binary exponentiation (square-and-multiply, arithmetic version)
# ---------------------------------------------------------------
def binary_mod_exp_370(a_370, b_370, m_370):
    """a^b mod m using % 2 and // 2. Theta(log b) multiplications."""
    base_370 = validate_inputs_370(a_370, b_370, m_370)
    result_370 = 1 % m_370
    while b_370 > 0:
        if b_370 % 2 == 1:                       # odd exponent: multiply in
            result_370 = (result_370 * base_370) % m_370
        base_370 = (base_370 * base_370) % m_370  # square the base
        b_370 = b_370 // 2                       # halve the exponent
    return result_370


# ---------------------------------------------------------------
# A4. Binary exponentiation with bitwise operations
# ---------------------------------------------------------------
def binary_mod_exp_bitwise_370(a_370, b_370, m_370):
    """Same as above but uses b & 1 and b >>= 1."""
    base_370 = validate_inputs_370(a_370, b_370, m_370)
    result_370 = 1 % m_370
    while b_370:
        if b_370 & 1:                            # lowest bit is 1 -> odd
            result_370 = (result_370 * base_370) % m_370
        base_370 = (base_370 * base_370) % m_370
        b_370 >>= 1                              # shift right = halve
    return result_370


# ---------------------------------------------------------------
# A3. Compare outputs for different bases, exponents and moduli
# ---------------------------------------------------------------
def compare_outputs_370():
    print("=" * 78)
    print("A3. Output comparison (naive vs binary vs bitwise vs Python pow)")
    print("=" * 78)
    test_cases_370 = [
        (2, 10, 1000),
        (3, 13, 7),
        (10, 25, 58),          # worked example from notes 4.6, answer 56
        (7, 0, 13),
        (5, 1, 1),
        (123456, 789, 1_000_000_007),
        (-4, 5, 9),
        (17, 1000, 97),
    ]
    random.seed(370)
    for _ in range(4):
        test_cases_370.append((random.randint(2, 10**6),
                               random.randint(0, 5000),
                               random.randint(2, 10**9)))

    print(f"{'a':>8} {'b':>6} {'m':>11} | {'naive':>11} {'binary':>11} "
          f"{'bitwise':>11} {'pow()':>11} | match")
    all_match_370 = True
    for a_370, b_370, m_370 in test_cases_370:
        n_370 = naive_mod_exp_370(a_370, b_370, m_370)
        bi_370 = binary_mod_exp_370(a_370, b_370, m_370)
        bw_370 = binary_mod_exp_bitwise_370(a_370, b_370, m_370)
        py_370 = pow(a_370, b_370, m_370)
        ok_370 = n_370 == bi_370 == bw_370 == py_370
        all_match_370 &= ok_370
        print(f"{a_370:>8} {b_370:>6} {m_370:>11} | {n_370:>11} {bi_370:>11} "
              f"{bw_370:>11} {py_370:>11} | {'YES' if ok_370 else 'NO'}")
    print(f"\nAll results match: {all_match_370}\n")


# ---------------------------------------------------------------
# A5. Show the input validation working
# ---------------------------------------------------------------
def validation_demo_370():
    print("=" * 78)
    print("A5. Input validation")
    print("=" * 78)
    cases_370 = [
        ("zero exponent  (5^0 mod 7)", (5, 0, 7)),
        ("zero exponent, m = 1 (5^0 mod 1)", (5, 0, 1)),
        ("negative base  (-3^3 mod 5)", (-3, 3, 5)),
        ("negative exponent (2^-1 mod 5)", (2, -1, 5)),
        ("invalid modulus (2^3 mod 0)", (2, 3, 0)),
        ("invalid modulus (2^3 mod -4)", (2, 3, -4)),
    ]
    for label_370, (a_370, b_370, m_370) in cases_370:
        try:
            r_370 = binary_mod_exp_bitwise_370(a_370, b_370, m_370)
            print(f"{label_370:<36} -> {r_370}")
        except ValueError as err_370:
            print(f"{label_370:<36} -> ValueError: {err_370}")
    print()


# ---------------------------------------------------------------
# A6. Timing naive vs binary for b = 10, 100, ..., 10^6
# ---------------------------------------------------------------
def time_function_370(func_370, a_370, b_370, m_370, repeats_370):
    """Average running time of func over a number of repeats."""
    start_370 = time.perf_counter()
    for _ in range(repeats_370):
        func_370(a_370, b_370, m_370)
    return (time.perf_counter() - start_370) / repeats_370


def timing_experiment_370():
    print("=" * 78)
    print("A6. Execution time, a = 123456789, m = 10^9 + 7")
    print("=" * 78)
    a_370, m_370 = 123456789, 1_000_000_007
    exponents_370 = [10 ** k for k in range(1, 7)]
    rows_370 = []
    print(f"{'b':>9} | {'naive (s)':>12} {'binary (s)':>12} "
          f"{'bitwise (s)':>12} | {'speedup':>10}")
    for b_370 in exponents_370:
        # more repeats for the small exponents so the timer is accurate
        naive_reps_370 = max(1, 100_000 // b_370)
        t_naive_370 = time_function_370(naive_mod_exp_370, a_370, b_370, m_370,
                                        naive_reps_370)
        t_bin_370 = time_function_370(binary_mod_exp_370, a_370, b_370, m_370,
                                      10_000)
        t_bit_370 = time_function_370(binary_mod_exp_bitwise_370, a_370, b_370,
                                      m_370, 10_000)
        speed_370 = t_naive_370 / t_bit_370
        rows_370.append([b_370, t_naive_370, t_bin_370, t_bit_370, speed_370])
        print(f"{b_370:>9} | {t_naive_370:>12.3e} {t_bin_370:>12.3e} "
              f"{t_bit_370:>12.3e} | {speed_370:>9.0f}x")

    with open("modexp_timing_370.csv", "w", newline="") as f_370:
        writer_370 = csv.writer(f_370)
        writer_370.writerow(["b", "naive_s", "binary_s", "bitwise_s",
                             "speedup_naive_over_bitwise"])
        writer_370.writerows(rows_370)

    plt.figure(figsize=(8, 5))
    plt.loglog(exponents_370, [r[1] for r in rows_370], "o-", label="Naive  O(b)")
    plt.loglog(exponents_370, [r[2] for r in rows_370], "s-",
               label="Binary (% and //)  O(log b)")
    plt.loglog(exponents_370, [r[3] for r in rows_370], "^-",
               label="Binary (bitwise)  O(log b)")
    plt.xlabel("Exponent b")
    plt.ylabel("Time (seconds)")
    plt.title(f"Naive vs Binary Modular Exponentiation ({STUDENT_ID_370})")
    plt.grid(True, which="both", alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig("modexp_timing_370.png", dpi=150)
    print("\nSaved modexp_timing_370.csv and modexp_timing_370.png\n")


if __name__ == "__main__":
    print(f"CSF302 Lab 4 Part A - Student {STUDENT_ID_370}\n")
    compare_outputs_370()
    validation_demo_370()
    timing_experiment_370()
