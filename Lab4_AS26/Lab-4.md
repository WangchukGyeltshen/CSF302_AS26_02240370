# CSF302 Lab 04: Modular and Matrix Exponentiation

**Name:** Wangchuk Gyeltshen
**Student No.:** 02240370

Every function and variable in the code ends in `_370` (the last three digits of my student number).

| File | Contents |
|---|---|
| `modular-exponentiation.py` | Part A (A1 to A6) |
| `matrix-exponentiation.py` | Part B (B1 to B9) |
| `modexp_output.txt`, `matrix_output.txt` | Full program output |
| `modexp_timing_370.csv/.png` | A6 timing data and graph |
| `matrix_benchmark_370.csv/.png` | B9 benchmark data and graph |

Run with `python modular-exponentiation.py` and `python matrix-exponentiation.py` (add `quick` to skip the slow d = 32 benchmark).

---

## Part A: Efficient Modular Exponentiation

### A1. Naive modular exponentiation

`naive_mod_exp_370(a, b, m)` multiplies the result by `a` exactly `b` times, reducing mod `m` after every step so the numbers never grow. This takes Θ(b) multiplications.

### A2. Binary exponentiation (square-and-multiply)

`binary_mod_exp_370(a, b, m)` uses `a^b = (a^2)^(b/2)` when `b` is even and multiplies one extra `a` into the result when `b` is odd. On each loop the base is squared and `b` is halved, so only Θ(log b) multiplications are needed.

### A3. Output comparison

All four methods (naive, binary, bitwise and Python's built-in `pow(a, b, m)`) were run on 12 test cases, including the worked example from the notes (10^25 mod 58 = 56), a zero exponent, `m = 1`, a negative base and four random cases.

```
       a      b           m |       naive      binary     bitwise       pow() | match
       2     10        1000 |          24          24          24          24 | YES
       3     13           7 |           3           3           3           3 | YES
      10     25          58 |          56          56          56          56 | YES
       7      0          13 |           1           1           1           1 | YES
       5      1           1 |           0           0           0           0 | YES
  123456    789  1000000007 |   182677862   182677862   182677862   182677862 | YES
      -4      5           9 |           2           2           2           2 | YES
      17   1000          97 |           6           6           6           6 | YES
  130300   2357   635243376 |   279922192   279922192   279922192   279922192 | YES
  550068   2288   714058374 |   201124272   201124272   201124272   201124272 | YES
  960967    700   305506281 |   213797908   213797908   213797908   213797908 | YES
  642246   4982   153975775 |    73020941    73020941    73020941    73020941 | YES

All results match: True
```

### A4. Bitwise version

`binary_mod_exp_bitwise_370` replaces `b % 2 == 1` with `b & 1` (checks the lowest bit) and `b //= 2` with `b >>= 1` (shifts every bit one place right, which halves `b`). It gives the same answers as A2.

### A5. Input validation

`validate_inputs_370` is called at the start of every version:

```
zero exponent  (5^0 mod 7)           -> 1
zero exponent, m = 1 (5^0 mod 1)     -> 0
negative base  (-3^3 mod 5)          -> 3
negative exponent (2^-1 mod 5)       -> ValueError: exponent b must be non-negative
invalid modulus (2^3 mod 0)          -> ValueError: modulus m must be >= 1
invalid modulus (2^3 mod -4)         -> ValueError: modulus m must be >= 1
```

The result starts at `1 % m` rather than `1`, so `b = 0` with `m = 1` correctly returns 0. A negative base is fixed by `a % m`, since Python's `%` always returns a value in `[0, m)` (for example, -3 mod 5 = 2, and 2^3 = 8 ≡ 3).

### A6. Execution time (a = 123456789, m = 10^9 + 7)

```
        b |    naive (s)   binary (s)  bitwise (s) |    speedup
       10 |    4.791e-07    3.890e-07    4.280e-07 |         1x
      100 |    3.372e-06    6.252e-07    7.211e-07 |         5x
     1000 |    3.732e-05    1.029e-06    1.136e-06 |        33x
    10000 |    3.784e-04    1.237e-06    1.333e-06 |       284x
   100000 |    3.535e-03    1.400e-06    1.567e-06 |      2256x
  1000000 |    4.006e-02    1.647e-06    1.838e-06 |     21796x
```

![A6 Timing Graph](modexp_timing_370.png)

### Reflection

Every method agreed with Python's built-in `pow` on all test cases, so the implementations are correct. The timings match the theory. On the log-log graph the naive line is straight with slope 1: each 10x increase in `b` makes it about 10x slower, which is Θ(b). The binary lines are almost flat: going from b = 10 to b = 10^6 (100,000 times larger) only raised the time from about 0.4 µs to 1.7 µs, because the loop only runs once per bit of `b` (about 20 iterations for 10^6). At b = 10^6 binary exponentiation was over 20,000 times faster. The bitwise version performed about the same as the `%`/`//` version. Python treats both as integer operations on small numbers, so the savings from bitwise operators are small here, though they matter more in compiled languages.

---

## Part B: Efficient Matrix Modular Exponentiation

### B1 and B2. Matrix multiplication and identity matrix

`mat_mult_mod_370(X, Y, m)` is the standard triple loop (O(d³)) with each entry reduced mod `m`. `identity_matrix_370(d)` returns the d × d matrix with 1s on the diagonal. It plays the same role for matrices that 1 plays for numbers (A × I = A), so it is the starting value for A^0.

### B3 and B4. Naive and binary matrix exponentiation

`naive_matrix_pow_370` multiplies the result by A, `n` times (O(n·d³)). `binary_matrix_pow_370` uses the same square-and-multiply loop as Part A, with matrix multiplication instead of number multiplication (O(d³ log n)). Both start from `I mod m` (not from A), which handles `n = 0` and `m = 1` correctly.

### B5. Comparison

```
Fibonacci Q      n = 10   m = 1000        match: YES
        89     55
        55     34
Identity 3x3     n = 25   m = 97          match: YES
2x2 negatives    n = 7    m = 13          match: YES
3x3 any, n = 0   n = 0    m = 50          match: YES   (gives I)
3x3 Tribonacci   n = 20   m = 1000000000  match: YES
2x2, m = 1       n = 4    m = 1           match: YES   (gives all zeros)
random 4x4       n = 32   m = 1000000007  match: YES
random 5x5       n = 122  m = 1000000007  match: YES

All results match: True
```

Q^10 mod 1000 = [[89, 55], [55, 34]] matches the worked example in notes 4.7.

### B6. Fibonacci mod m

With Q = [[1, 1], [1, 0]], Q^n = [[F(n+1), F(n)], [F(n), F(n-1)]], so `fibonacci_mod_370(n, m)` returns entry [0][1] of Q^n mod m. It was checked against a simple loop:

```
     n           m |      matrix   iterative | match
     0        1000 |           0           0 | YES
     1        1000 |           1           1 | YES
    10        1000 |          55          55 | YES
   100  1000000007 |   687995182   687995182 | YES
  1000        1000 |         875         875 | YES
  5000  1000000007 |   976496506   976496506 | YES
```

### B7. F(10^18) mod (10^9 + 7)

```
n = 10^18 has 60 bits, 24 of them are 1
F(10^18) mod (10^9 + 7) = 209783453
Time taken: 0.143 ms
```

A loop would need 10^18 steps (thousands of years). Binary exponentiation only needed 60 squarings and 24 extra multiplications of 2 × 2 matrices.

### B8. Counting walks in a directed graph

If A is the adjacency matrix of a graph, entry (A^k)[u][v] is the number of walks of exactly k edges from u to v. Test graph: 0→1, 0→2, 1→2, 2→0, 2→3, 3→1.

```
Adjacency matrix A:          A^3:
     0  1  1  0                   1  2  1  1
     0  0  1  0                   0  2  1  0
     1  0  0  1                   1  0  2  1
     0  1  0  0                   1  0  0  1

from  to    k |      matrix  brute force | match
   0   0    3 |           1            1 | YES
   0   3    2 |           1            1 | YES
   1   0    2 |           1            1 | YES
   3   3    4 |           0            0 | YES
   0   2    5 |           3            3 | YES
   2   1    8 |          10           10 | YES
   0   0   12 |          41           41 | YES

Walks 0 -> 3 with k = 10^15 edges, mod 10^9+7: 949502070
```

Example: the single 3-edge walk from 0 back to 0 is 0→1→2→0. Every matrix answer matched a brute-force search that tries all walks.

### B9. Benchmark (m = 10^9 + 7)

Results at the largest exponent, n = 2^12 = 4096 (full table in `matrix_output.txt`):

| d | Naive (s) | Binary (s) | Speedup |
|---|---|---|---|
| 2 | 0.0041 | 0.000021 | 199x |
| 4 | 0.0180 | 0.000094 | 191x |
| 8 | 0.1191 | 0.000426 | 280x |
| 16 | 0.8025 | 0.002816 | 285x |
| 32 | 5.9389 | 0.019858 | 299x |

![B9 Benchmark Graph](matrix_benchmark_370.png)

### Reflection

Naive and binary matrix exponentiation gave identical results for every matrix, exponent and modulus tested, including edge cases (n = 0, m = 1, negative entries). The benchmark matches the expected complexities. In the left graph, every naive line doubles in time when n doubles (O(n·d³)). In the right graph, the binary lines rise only slightly, since doubling n adds just one more squaring step (O(d³ log n)). From d = 4 upwards, doubling d makes both methods about 6 to 8 times slower, close to the 2³ = 8 expected from the d³ cost of each multiplication. The speedup at a fixed n stays roughly the same for every d (about 200 to 300x at n = 4096), because both methods pay the same d³ per multiplication and only differ in how many multiplications they do (4096 vs about 13). The key result is B7: the same idea computes F(10^18) in a fraction of a millisecond, which a loop could never finish.
