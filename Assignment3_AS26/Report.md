# CSF302 Assignment 3: Fixing a Slow Quicksort

**Name:** Wangchuk Gyeltshen
**Student number:** 02240370
**Module:** CSF302 Design and Analysis of Algorithms

---

## 1. Problem

A bank in Thimphu sorts its daily mobile-payment transactions by amount every night. The data often arrives already sorted and has many repeated amounts (Nu 100 and Nu 500 top-ups). A textbook quicksort worked on random test data but ran very slowly or crashed with `RecursionError` on real data. Both functions below sort a list of integers in place; `sorted()` and `list.sort()` are used only in the tests and for comparison. All variable names in the code carry the suffix `_370` (from student number 02240370).

## 2. Part A: Implementation (`sorts.py`)

**`quicksort_basic(a)`** is the textbook version: Lomuto partition with the last element `a[hi]` as pivot, then two recursive calls.

**`quicksort_improved(a, cutoff=16)`** makes four changes:

1. **Random pivot.** The pivot is `a[random.randint(lo, hi)]`, so sorted input is no longer a worst case.
2. **Three-way partition.** The part is split into `< pivot`, `= pivot` and `> pivot` (Dutch national flag). All copies of the pivot are finished in one pass, so long runs of Nu 100 or Nu 500 do not cause bad splits. With Lomuto, equal keys all go to one side, which is the same worst case as sorted data.
3. **Insertion sort for small parts.** Parts of size ≤ `cutoff` are finished with insertion sort.
4. **Recurse on the smaller part, loop on the larger.** Inside a `while` loop, the function calls itself only on the smaller of the two outer parts and then moves `lo` or `hi` to keep working on the larger part. Each recursive call is on at most half the elements, so the recursion depth is at most log₂ n (about 17 for n = 100,000).

## 3. Part B: Testing (`test_sorts.py`)

Run with `python -m unittest test_sorts -v`. Every check sorts a copy with `quicksort_basic` and with `quicksort_improved` for every cutoff in {1, 4, 8, 16, 32, 64}, and compares with `sorted()`.

| Test | What it checks | Result |
|---|---|---|
| `test_random_lists` | 500 random lists, length 0 to 200, values −1000 to 1000 | Pass |
| `test_random_lists_with_duplicates` | 500 random lists of only Nu 50, 100, 500, 1000 | Pass |
| `test_empty_list`, `test_one_element`, `test_two_elements` | Smallest inputs | Pass |
| `test_all_equal` | 300 copies of 100 | Pass |
| `test_already_sorted`, `test_reverse_sorted` | 300 sorted / reverse-sorted values | Pass |
| `test_negative_numbers` | Mixed negatives, and 300 negatives in reverse order | Pass |
| `test_original_list_is_changed_in_place` | The same list object is sorted and `None` is returned | Pass |
| `test_basic_crashes_on_large_sorted_input` | Documents the bug: `quicksort_basic` on 5,000 sorted values raises `RecursionError` | Pass |
| `test_improved_on_large_sorted_and_duplicate_input` | `quicksort_improved` sorts 100,000 sorted values and 100,000 values from 0 to 9 | Pass |
| `test_improved_recursion_depth_is_logarithmic` | With only 60 extra stack frames allowed, 100,000 sorted, reverse and all-equal values still sort | Pass |
| `test_bad_cutoff` | `cutoff = 0` raises `ValueError` | Pass |

Output: `Ran 14 tests ... OK` (see `test_output.txt`).

## 4. Part C: Analysis

Machine: Intel Core i9-14900HX laptop, Python 3.10.12, default recursion limit (1,000). Each time is the best of 3 runs on fresh copies of the same list, in a separate process stopped after 60 s (`python timing.py main`). Cutoff = 16.

### 4.1 Timing tables

**Table 1: random values (0 to 1,000,000)**

| n | quicksort_basic (ms) | quicksort_improved (ms) | sorted() (ms) |
|---:|---:|---:|---:|
| 1,000 | 0.512 | 0.717 | 0.038 |
| 2,000 | 1.30 | 1.58 | 0.104 |
| 4,000 | 2.36 | 3.81 | 0.252 |
| 8,000 | 5.22 | 7.81 | 0.546 |
| 16,000 | 12.18 | 18.72 | 1.08 |
| 32,000 | 26.64 | 42.26 | 2.48 |
| 64,000 | 55.25 | 90.59 | 5.31 |

**Table 2: already sorted**

| n | quicksort_basic (ms) | quicksort_improved (ms) | sorted() (ms) |
|---:|---:|---:|---:|
| 1,000 | **RecursionError** | 0.758 | 0.003 |
| 2,000 | **RecursionError** | 1.72 | 0.006 |
| 4,000 | **RecursionError** | 3.47 | 0.013 |
| 8,000 | **RecursionError** | 7.75 | 0.025 |
| 16,000 | **RecursionError** | 18.84 | 0.056 |
| 32,000 | **RecursionError** | 38.31 | 0.105 |
| 64,000 | **RecursionError** | 82.78 | 0.213 |

**Table 3: many duplicates (values 0 to 9)**

| n | quicksort_basic (ms) | quicksort_improved (ms) | sorted() (ms) |
|---:|---:|---:|---:|
| 1,000 | 2.63 | 0.194 | 0.034 |
| 2,000 | 10.63 | 0.341 | 0.070 |
| 4,000 | 40.44 | 0.714 | 0.151 |
| 8,000 | 168.17 | 1.34 | 0.332 |
| 16,000 | **RecursionError** | 2.75 | 0.610 |
| 32,000 | **RecursionError** | 5.71 | 1.22 |
| 64,000 | **RecursionError** | 11.93 | 2.39 |

![Figure 1](timing_graph.png)

**Figure 1:** Running time on log-log axes for the three input types. A red x marks a `RecursionError`.

**Observations.**
- **Random data:** all three grow like n log n (time roughly doubles plus a little when n doubles). `quicksort_basic` is about 1.6× faster than `quicksort_improved` here. The three-way partition does two comparisons per element instead of one, uses a `while` loop instead of `for ... in range`, and calls `random.randint`. This extra work is the price of protection against bad inputs.
- **Sorted data:** `quicksort_basic` crashed for **every** n from 1,000 to 64,000. `quicksort_improved` takes about the same time as on random data (82.8 ms vs 90.6 ms at n = 64,000).
- **Duplicates:** `quicksort_basic` grows about 4× per doubling (Θ(n²)) and crashes from n = 16,000. At n = 8,000 the improved version is **125× faster** (168.2 ms vs 1.34 ms).

### 4.2 Why the basic version is slow: T(n) = T(n − 1) + Θ(n)

On sorted input, the last element is the largest. Lomuto moves all other n − 1 elements to the left part and leaves the right part empty. Partitioning costs about cn, and the next call is on n − 1 elements:

```
T(n) = T(n − 1) + cn
     = cn + c(n − 1) + c(n − 2) + ... + c·1
     = c · n(n + 1) / 2
     = Θ(n²)
```

The recursion depth is also n, because each call removes only one element. Python's default recursion limit is 1,000 frames, so every sorted list of 1,000 or more values raises `RecursionError` before the Θ(n²) time even matters.

With many duplicates the same thing happens inside each block of equal values: every element is `<=` the pivot, so the split is again n − 1 and 0. Each of the 10 values has about n/10 copies, giving about 10 · (n/10)² / 2 = n²/20 steps (Θ(n²)) and a depth of about n/10. That is why the crash starts between n = 8,000 (depth ≈ 800) and n = 16,000 (depth ≈ 1,600).

To measure the time itself, `python timing.py deep` reruns `quicksort_basic` on sorted data with the recursion limit raised:

| n | Time (s) | T(n) / T(n/2) |
|---:|---:|---:|
| 1,000 | 0.027 |  |
| 2,000 | 0.104 | 3.85 |
| 4,000 | 0.421 | 4.03 |
| 8,000 | 1.716 | 4.08 |
| 16,000 | 6.852 | 3.99 |
| 32,000 | 27.195 | 3.97 |

![Figure 2](basic_sorted_quadratic.png)

**Figure 2:** `quicksort_basic` on sorted data with the recursion limit raised. It lies exactly on the n² reference line.

Each doubling of n multiplies the time by about 4, exactly as Θ(n²) predicts. At n = 64,000 it would take about 4 × 27.2 ≈ 109 s, against 0.083 s for `quicksort_improved`.

### 4.3 Choosing the cutoff

`quicksort_improved` on n = 100,000 random values, best of 5 runs (`python timing.py cutoff`):

| cutoff | 1 | 4 | 8 | 16 | 32 | 64 |
|---|---:|---:|---:|---:|---:|---:|
| Time (s) | 0.1790 | 0.1545 | 0.1501 | **0.1454** | 0.1543 | 0.1661 |

![Figure 3](cutoff_graph.png)

**Figure 3:** Time against cutoff. The best cutoff is shown in green.

**Chosen cutoff: 16.** It is 19% faster than cutoff = 1 (no insertion sort). Below 16, too many tiny quicksort calls are made. Above 16, the Θ(k²) cost of insertion sort on parts of size k starts to dominate.

### 4.4 Comparison with Python's `sorted()`

`python timing.py builtin`, best of 5 runs, n = 100,000:

| Input (n = 100,000) | quicksort_improved (s) | sorted() (s) | improved / sorted() |
|---|---:|---:|---:|
| random | 0.1386 | 0.0095 | 14.6× |
| sorted | 0.1398 | 0.0003 | 465.8× |
| duplicates | 0.0201 | 0.0040 | 5.0× |

`sorted()` is 5× to 466× faster. On sorted input it is 466× faster because Timsort finds the one existing run and finishes in Θ(n). To separate the algorithm from the language, `python timing.py compare` counts comparisons on the random input: **2,977,940** for `quicksort_improved` and **1,528,980** for `sorted()`, a ratio of **1.95**.

---

## 5. Part D: Critical Reflection

**Why did the basic quicksort fail on sorted data, and which assumption did real data break?**
The average-case Θ(n log n) analysis assumes every input order is equally likely, so the last element is a random pivot that usually splits the list into reasonable parts. The bank's data breaks this assumption. It is already sorted, so the pivot is always the maximum, and it has many equal amounts, so Lomuto sends all of them to one side. Both give T(n) = T(n − 1) + Θ(n). My deep run confirmed the 4× growth per doubling (27.2 s at n = 32,000). With the default limit, the depth of n made it crash at every size I tested. A random pivot makes the expected running time independent of the input order, and three-way partitioning handles the duplicates.

**Insertion sort is Θ(n²). Why does using it for small parts make quicksort faster?**
Θ(n²) only matters when n is large. For parts of at most 16 elements, insertion sort is a tight loop with no function calls, no random pivot and no partition bookkeeping. Each part costs at most about 16² steps, and there are about n/16 parts, so the extra work is Θ(16n), which is Θ(n) and does not change the n log n total. Most of quicksort's overhead is in the very many tiny calls near the leaves, and insertion sort removes them. Cutoff 16 cut the time from 0.179 s to 0.145 s. At cutoff 64, the quadratic cost showed again (0.166 s).

**Why is `sorted()` still faster, and how much is algorithm versus language?**
On random data `sorted()` was 14.6× faster. The comparison count shows my quicksort does 1.95× as many comparisons, so about 2× comes from the algorithm: Timsort uses merging and binary insertion, and my three-way partition compares many elements twice. The other ≈ 7.5× (14.6 / 1.95) comes from the language: `sorted()` is written in C, while every comparison, swap and loop step in my code runs through the Python interpreter. On already sorted data the algorithm matters most: Timsort detects the run and is Θ(n), which is why the gap there is 466×.

---

## 6. Use of AI

Claude (Anthropic) was used as an assistant for this assignment.

- **Code:** Claude helped write `sorts.py`, `test_sorts.py` and `timing.py` from the assignment specification.
- **Checking:** I checked the code by comparing both sorts with `sorted()` on over 1,000 random lists and all the required edge cases (14 tests, all pass), by confirming the `RecursionError` on sorted data, and by checking that the measured growth rates match the Θ(n log n) and Θ(n²) analysis.

## 7. Files in this folder

| File | Purpose |
|---|---|
| `sorts.py` | Part A: `quicksort_basic`, `quicksort_improved` |
| `test_sorts.py` | Part B: 14 unit tests |
| `timing.py` | Part C: all timing runs and graphs (`main`, `deep`, `cutoff`, `builtin`, `compare`) |
| `timing_random.csv`, `timing_sorted.csv`, `timing_duplicates.csv`, `basic_sorted_deep.csv`, `cutoff_results.csv`, `builtin_results.csv` | Raw results |
| `timing_graph.png`, `basic_sorted_quadratic.png`, `cutoff_graph.png` | Figures 1 to 3 |
| `*_output.txt` | Console output of each run |
