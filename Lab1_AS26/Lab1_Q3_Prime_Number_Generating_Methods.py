import time
import csv
import math

# 1. Naive Trial Division: checks EVERY number from 2 to n-1
def Is_Prime_Naive_370(n):
    if n < 2:
        return False
    for divisor in range(2, n):
        if n % divisor == 0:
            return False
    return True


def Generate_Primes_Naive_370(limit):
    #Returns a list of all primes up to and including 'limit'.
    prime_list = []
    for candidate in range(2, limit + 1):
        if Is_Prime_Naive_370(candidate):
            prime_list.append(candidate)
    return prime_list

# 2. Optimized Trial Division: only checks divisors up to sqrt(n)
def Is_Prime_Optimized_370(n):
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False

    upper_bound = int(math.isqrt(n))
    for divisor in range(3, upper_bound + 1, 2):
        if n % divisor == 0:
            return False
    return True


def Generate_Primes_Optimized_370(limit):
    prime_list = []
    for candidate in range(2, limit + 1):
        if Is_Prime_Optimized_370(candidate):
            prime_list.append(candidate)
    return prime_list

# 3. Sieve of Eratosthenes
def Sieve_Of_Eratosthenes_370(limit):
    #Builds a boolean array 'is_prime[0..limit]'.
    #Starting from 2, marks all multiples of each found prime as
    #NOT prime. Whatever remains True at the end is prime.
    if limit < 2:
        return []

    is_prime = [True] * (limit + 1)
    is_prime[0] = False
    is_prime[1] = False

    for candidate in range(2, int(math.isqrt(limit)) + 1):
        if is_prime[candidate]:
            for multiple in range(candidate * candidate, limit + 1, candidate):
                is_prime[multiple] = False

    prime_list = [number for number in range(2, limit + 1) if is_prime[number]]
    return prime_list

# Timing helper
def Time_Function_370(func, *args):
    start_time = time.perf_counter()
    result = func(*args)
    end_time = time.perf_counter()
    return (end_time - start_time), len(result)


def Measure_Prime_Algorithms_370(input_sizes, naive_limit_cutoff, optimized_limit_cutoff):

    #naive_limit_cutoff: naive trial division is O(N * n) and becomes impractically slow, so it is only run for N <= naive_limit_cutoff.
    #optimized_limit_cutoff: optimized trial division is O(N * sqrt(n)); it is only run for N <= optimized_limit_cutoff.
    #Sieve of Eratosthenes is fast enough to run for every size.
    
    results = []

    for N in input_sizes:
        row = {"N": N}

        #Naive Trial Division 
        if N <= naive_limit_cutoff:
            elapsed, count = Time_Function_370(Generate_Primes_Naive_370, N)
            row["naive_trial_division_sec"] = elapsed
            row["naive_prime_count"] = count
        else:
            row["naive_trial_division_sec"] = None
            row["naive_prime_count"] = None

        #Optimized Trial Division 
        if N <= optimized_limit_cutoff:
            elapsed, count = Time_Function_370(Generate_Primes_Optimized_370, N)
            row["optimized_trial_division_sec"] = elapsed
            row["optimized_prime_count"] = count
        else:
            row["optimized_trial_division_sec"] = None
            row["optimized_prime_count"] = None

        #Sieve of Eratosthenes
        elapsed, count = Time_Function_370(Sieve_Of_Eratosthenes_370, N)
        row["sieve_sec"] = elapsed
        row["sieve_prime_count"] = count

        results.append(row)

        def fmt(x):
            return f"{x:.6f}" if x is not None else "N/A (skipped: too slow)"

        print(f"N = {N:>9,} | "
              f"Naive = {fmt(row['naive_trial_division_sec'])} s | "
              f"Optimized = {fmt(row['optimized_trial_division_sec'])} s | "
              f"Sieve = {row['sieve_sec']:.6f} s | "
              f"primes found = {row['sieve_prime_count']}")

    return results


def Save_Results_To_CSV_370(results, filename):
    fieldnames = ["N", "naive_trial_division_sec", "naive_prime_count",
                  "optimized_trial_division_sec", "optimized_prime_count",
                  "sieve_sec", "sieve_prime_count"]
    with open(filename, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(results)


if __name__ == "__main__":
    INPUT_SIZES_370 = [10_000, 50_000, 100_000, 500_000, 1_000_000]

    # Naive trial division is O(N*n) -> for N=500,000 this is roughly
    # hundreds of millions of modulo operations in pure Python, and for
    # N=1,000,000 it is on the order of a billion+ operations, which would
    # take many minutes to hours. It is therefore only measured up to 100,000
    # and the trend from smaller sizes is used to reason about larger N.
    NAIVE_CUTOFF_370 = 100_000

    # Optimized trial division is O(N*sqrt(n)) -> still runs for up to
    # 500,000 in a reasonable time, but 1,000,000 becomes noticeably slow,
    # so it is capped at 500,000 for this measurement.
    OPTIMIZED_CUTOFF_370 = 500_000

    print("=" * 90)
    print("QUESTION 3: Prime Generation Methods (Naive / Optimized Trial Division / Sieve)")
    print("=" * 90)

    prime_results_370 = Measure_Prime_Algorithms_370(
        INPUT_SIZES_370, NAIVE_CUTOFF_370, OPTIMIZED_CUTOFF_370
    )
    Save_Results_To_CSV_370(prime_results_370, "q3_prime_results_370.csv")
    print("\nResults saved to q3_prime_results_370.csv")