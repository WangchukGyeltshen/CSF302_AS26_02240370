# CSF302 Lab 06: Dynamic Programming

**Name:** Wangchuk Gyeltshen
**Student No.:** 02240370

Every function and variable in the code ends in `_370` (the last three digits of my student number).

| File | Contents |
|---|---|
| `rod-cutting.py` | Q1 |
| `matrix-chain.py` | Q2 |
| `lcs.py` | Q3 (`python lcs.py diff old.txt new.txt` diffs any two files) |
| `notes_v1.txt`, `notes_v2.txt` | Sample text files for the Q3.5 diff |
| `rod_output.txt`, `matrix_chain_output.txt`, `lcs_output.txt` | Full program output |
| `rod_calls_370.csv/.png`, `lcs_timing_370.csv/.png` | Result tables and graphs |

**What dynamic programming means here:** a problem is split into smaller subproblems, and many of these subproblems repeat. Instead of solving the same subproblem again and again, DP solves each one once, stores the answer in a table, and looks it up the next time it is needed.

---

## Q1: Rod Cutting

A rod of length n can be cut into pieces, and a piece of length i sells for p[i]. The goal is the cuts that give the most money. If the first piece has length i, the rest is just a smaller rod of length n − i, so:

r(n) = max over i = 1..n of ( p[i] + r(n − i) ), with r(0) = 0.

### Implementation

- **Naive (`cut_rod_naive_370`):** uses the formula directly. Each call tries every first piece and recurses on the rest, so the same smaller rods are solved many times.
- **Top-down memoized (`cut_rod_memo_370`):** the same recursion, but each answer `r[j]` is saved. A later call for the same j returns the saved value at once. `None` marks "not solved yet".
- **Bottom-up (`cut_rod_bottom_up_370`):** fills r[1], r[2], ..., r[n] in order with a double loop. Every r[j − i] it needs is already in the table, so no recursion is needed.
- **Pieces:** both DP versions store `s[j]`, the best first piece for length j. The pieces are read off by taking s[n], then s[n − s[n]], and so on. Comparisons use a strict `>`, so on a tie the smallest first piece is kept (same as notes 6.2).

### Q1.4 Revenue and pieces, n = 1 to 10

| n | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Max revenue | 1 | 5 | 8 | 10 | 13 | 17 | 18 | 22 | 25 | 30 |
| Pieces | [1] | [2] | [3] | [2, 2] | [2, 3] | [6] | [1, 6] | [2, 6] | [3, 6] | [10] |

All three versions gave the same revenue for every n, and the two DP versions gave the same pieces. The revenues match the table in notes 6.2. For n = 7, [2, 2, 3] also earns 18, but [1, 6] is printed because the smallest first piece wins ties.

### Q1.5 Recursive calls and time (p[i] = 3i for i > 10)

| n | Naive calls | Memo calls | Bottom-up calls | Bottom-up loop steps | Naive (s) | Memo (s) | Bottom-up (s) | Revenue |
|---|---|---|---|---|---|---|---|---|
| 5 | 32 | 16 | 0 | 15 | 0.0000 | 0.000006 | 0.000003 | 13 |
| 10 | 1,024 | 56 | 0 | 55 | 0.0002 | 0.000011 | 0.000007 | 30 |
| 15 | 32,768 | 121 | 0 | 120 | 0.0056 | 0.000017 | 0.000010 | 45 |
| 20 | 1,048,576 | 211 | 0 | 210 | 0.2114 | 0.000035 | 0.000027 | 60 |
| 25 | 33,554,432 | 326 | 0 | 325 | 6.7513 | 0.000052 | 0.000027 | 75 |

![Q1 Graph](rod_calls_370.png)

### Q1.6 Why the counts are so different

- **Naive = 2ⁿ calls exactly.** A call for length n makes one call for each of n − 1, n − 2, ..., 0, so T(n) = 1 + T(0) + ... + T(n − 1) = 2ⁿ. Every extra unit of length doubles the work. That is why each step of +5 in the table makes it 32 times slower (0.21 s to 6.75 s). Most of these calls repeat work: for n = 25 there are only 26 different subproblems (lengths 0 to 25), yet the naive version solves them 33.5 million times. For example, r(1) is solved 2²³ times (over 8 million).
- **Memoized = 1 + n(n + 1)/2 calls.** Each length j does its loop only once and makes j calls. Every call after the first one for a length is a quick table lookup. Total: 1 + (1 + 2 + ... + n), which is Θ(n²): only 326 calls for n = 25.
- **Bottom-up = 0 recursive calls.** It checks the same n(n + 1)/2 (length, first piece) pairs, but with plain loops. It does the same Θ(n²) work as memoization without the cost of function calls, so it was the fastest version.

At n = 25 the naive version took 6.75 s, while the DP versions took about 0.00005 s, roughly 130,000 to 250,000 times faster. The only difference is that DP stores answers instead of solving them again.

---

## Q2: Matrix Chain Multiplication

Multiplying a p × q matrix by a q × r matrix costs p·q·r scalar multiplications. The final product is the same for any bracketing, but the cost is not. A_i has size dims[i − 1] × dims[i].

### Implementation

- **Q2.1 `matrix_chain_order_370(dims)`** fills `m[i][j]`, the cheapest cost for A_i..A_j, for chains of length 2, then 3, and so on up to n. For each (i, j) it tries every split k:
  m[i][j] = min over k of ( m[i][k] + m[k+1][j] + dims[i−1]·dims[k]·dims[j] ).
  The best k is stored in `s[i][j]`. This takes Θ(n³) time.
- **Q2.2 `parenthesize_370(s, i, j)`** prints `A{i}` for a single matrix. Otherwise it splits at s[i][j] and wraps both halves in brackets.
- **Q2.3 `brute_force_chain_370`** is the same recursion without a table. It tries every k at every level, so it ends up costing every possible bracketing, in 3ⁿ⁻¹ recursive calls.
- **`left_to_right_cost_370`** costs (((A1A2)A3)...An). The running product is always dims[0] × dims[i], so its cost is the sum of dims[0]·dims[i]·dims[i+1].

### Test 1: ⟨30, 35, 15, 5, 10, 20, 25⟩

```
  m[i][j] (minimum cost, i = row, j = column):
              1       2       3       4       5       6
     1        0   15750    7875    9375   11875   15125
     2                0    2625    4375    7125   10500
     3                        0     750    2500    5375
     4                                0    1000    3500
     5                                        0    5000
     6                                                0
  s[i][j] (best split k):
          2   3   4   5   6
     1    1   1   3   3   3
     2        2   3   3   3
     3            3   3   3
     4                4   5
     5                    5
  DP optimal cost      : 15,125   ((A1(A2A3))((A4A5)A6))
  Brute-force cost     : 15,125   ((A1(A2A3))((A4A5)A6))  (243 recursive calls, 42 possible orders)
  Left-to-right cost   : 40,500   (((((A1A2)A3)A4)A5)A6)
```

The answer matches the expected 15,125. s[1][6] = 3 means the last multiplication is (A1..A3) × (A4..A6).

### Results for all seven chains

| Chain | Dimensions | n | DP optimal | Brute force | Left to right | Saving | Optimal parenthesisation |
|---|---|---|---|---|---|---|---|
| Test 1 | 30, 35, 15, 5, 10, 20, 25 | 6 | 15,125 | 15,125 | 40,500 | 62.7% | ((A1(A2A3))((A4A5)A6)) |
| Test 2 | 5, 4, 6, 2, 7 | 4 | 158 | 158 | 250 | 36.8% | ((A1(A2A3))A4) |
| Random 1 | 9, 42, 20, 39, 35 | 4 | 26,865 | 26,865 | 26,865 | 0.0% | (((A1A2)A3)A4) |
| Random 2 | 19, 44, 7, 20, 41, 40 | 5 | 28,392 | 28,392 | 55,252 | 48.6% | ((A1A2)((A3A4)A5)) |
| Random 3 | 11, 39, 49, 2, 32, 5, 45 | 6 | 6,440 | 6,440 | 27,038 | 76.2% | ((A1(A2A3))((A4A5)A6)) |
| Random 4 | 22, 40, 38, 20, 44, 37, 17, 22 | 7 | 104,584 | 104,584 | 127,402 | 17.9% | ((A1(A2(A3(A4(A5A6)))))A7) |
| Random 5 | 24, 48, 6, 33, 26, 21, 37, 45, 43 | 8 | 47,790 | 47,790 | 150,408 | 68.2% | ((A1A2)(((((A3A4)A5)A6)A7)A8)) |

### Discussion

The DP agreed with the brute-force search on every chain, including the 8-matrix chain. That chain has 429 possible bracketings, and the brute force needed 2,187 (= 3⁷) recursive calls to check them all. The DP only fills n(n − 1)/2 = 28 table cells, each trying at most 7 splits.

Choosing the order matters a lot. The plain left-to-right order cost up to 4.2 times more than the optimum (Random 3: 27,038 vs 6,440), and 2.7 times more on the CLRS chain. The best orders multiply early by a matrix with a small dimension: dims[3] = 5 in Test 1, and the 2 in Random 3. This keeps every intermediate result small. In Random 1, left to right happened to be the optimal order already, so the saving was 0%. The DP does not assume any order is better. It finds the best one in every case.

---

## Q3: Longest Common Subsequence

A subsequence keeps some characters in their original order but does not need them to be next to each other. c[i][j] is the LCS length of the first i characters of X and the first j characters of Y:
- if x_i = y_j: c[i][j] = c[i−1][j−1] + 1 (diagonal)
- otherwise: c[i][j] = max(c[i−1][j], c[i][j−1]) (up or left; up on a tie, as in notes 6.4)

### Q3.1 Table for X = ABCBDAB, Y = BDCABA

`\` = diagonal (match), `^` = up, `<` = left, `*` = on the traceback path.

```
        j     0    1    2    3    4    5    6
  i                B    D    C    A    B    A
  0         0    0    0    0    0    0    0
  1   A     0   ^0   ^0   ^0   \1   <1   \1
  2   B     0   \1*  <1*  <1   ^1   \2   <2
  3   C     0   ^1   ^1   \2*  <2*  ^2   ^2
  4   B     0   \1   ^1   ^2   ^2   \3*  <3
  5   D     0   ^1   \2   ^2   ^2   ^3*  ^3
  6   A     0   ^1   ^2   ^2   \3   ^3   \4*
  7   B     0   \1   ^2   ^2   ^3   \4   ^4*
```

### Q3.2 Reconstruction

Starting at c[7][6] = 4, the traceback follows the arrows back to row or column 0. It collects the character at every `\` cell, which gives **BCBA**, the same LCS as in notes 6.4. BDAB and BCAB are also LCSs of length 4. A different tie rule (left instead of up) would return one of those.

### Q3.3 Space-optimised length

`lcs_length_two_rows_370` keeps only the previous row and the current row. Each cell only needs the cell above, the cell to the left and the cell diagonally up-left. It swaps the strings so the row is as short as possible, so it uses O(min(m, n)) space instead of O(mn). It returned 4 for the example. It cannot rebuild the LCS itself, because the earlier rows, and so the path, are thrown away.

### Q3.4 DP vs brute force (random strings over A to D)

The brute force tries all 2ᵐ subsequences of X (each bit of a number from 0 to 2ᵐ − 1 says whether to keep a character) and checks each against Y.

| Length | Subsequences tried | DP (s) | Brute force (s) | LCS length |
|---|---|---|---|---|
| 5 | 32 | 0.000014 | 0.000025 | 3 |
| 8 | 256 | 0.000018 | 0.000170 | 6 |
| 10 | 1,024 | 0.000023 | 0.000835 | 5 |
| 12 | 4,096 | 0.000027 | 0.004003 | 7 |
| 14 | 16,384 | 0.000037 | 0.021418 | 7 |
| 16 | 65,536 | 0.000054 | 0.105565 | 6 |
| 18 | 262,144 | 0.000075 | 0.280354 | 13 |

(All 14 lengths are in `lcs_output.txt`. The DP, two-row and brute-force lengths matched every time.)

![Q3.4 Graph](lcs_timing_370.png)

The brute force roughly doubles with every extra character, which shows as a straight line on the log scale. At length 18 it was about 3,700 times slower than the DP. The DP fills (m + 1)(n + 1) cells, only 361 at length 18, so its time barely changes. At length 30 the brute force would need over a billion subsequences, while the DP would fill about 1,000 cells.

### Q3.5 Line-by-line diff

`diff_lines_370` runs the same LCS table on lists of lines instead of characters. Lines in the LCS are printed unchanged, lines only in the old file get `-`, and lines only in the new file get `+`. Since the LCS keeps as many lines as possible, the diff shows the fewest changes.

```
  CSF302 study plan
  Monday: revise quicksort
+ Monday evening: counting sort
  Tuesday: practise rod cutting
  Wednesday: matrix chain examples
- Thursday: rest
  Friday: LCS table by hand
+ Friday evening: optimal BST
  Saturday: past paper
+ Sunday: check answers

7 old lines, 9 new lines: 6 unchanged (LCS length), 1 removed, 3 added
```

Check: 7 old lines − 1 removed = 6 kept, and 6 kept + 3 added = 9 new lines.
