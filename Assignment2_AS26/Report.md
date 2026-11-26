# CSF302 Assignment 2: Closest Pair of Camera Traps

**Name:** Wangchuk Gyeltshen
**Student number:** 02240370
**Module:** CSF302 Design and Analysis of Algorithms

---

## 1. Problem

Camera traps in Jigme Dorji National Park sit on a map grid. Two traps that are very close together record the same animals and waste batteries, so the field team wants the closest pair of traps in order to move one of them. With tens of thousands of traps, checking every pair is too slow.

- **Input:** a list of n ≥ 2 points (x, y).
- **Output:** (d, i, j), the smallest distance d and the indices i < j of the two points.

Example:

```
points = [(2, 3), (12, 30), (40, 50), (5, 1), (12, 10), (3, 4)]
output = (1.414..., 0, 5)        # (2, 3) and (3, 4)
```

All variable names in the code carry the suffix `_370` (from student number 02240370).

---

## 2. Part A: Implementation (`closest.py`)

### 2.1 Brute force: `closest_pair_brute`

Checks all n(n−1)/2 pairs and keeps the smallest distance. This is Θ(n²).

### 2.2 Divide and conquer: `closest_pair`

1. **Sort** the point indices by x once (Θ(n log n)). Indices are used instead of the points themselves so the original positions i and j can be returned.
2. **Divide** at the middle index into a left half and a right half. Splitting by index (not by x value) keeps the halves equal even when many points share the same x.
3. **Conquer:** solve each half recursively. Base case: 3 or fewer points are checked directly.
4. **Combine:** let δ be the smaller of the two half answers. Only a pair with one point on each side and both within δ of the dividing line can beat δ, so the points in the strip of width 2δ are checked in y order. Each point is compared only with the following points whose y differs by less than δ (at most 7 of them).
5. Each call also returns its points **sorted by y**, merged from the two halves like merge sort. The strip therefore never has to be re-sorted, which keeps the combine step at Θ(n).

Running `python closest.py` on the example gives `(1.4142135623730951, 0, 5)` for both functions, matching the expected output.

---

## 3. Part B: Testing (`test_closest.py`)

Tests use Python's built-in `unittest`. Run them from the `Assignment2_AS26` folder with:

```
python -m unittest test_closest -v
```

Every test checks that the result is a valid answer: `i < j`, both indices are in range, and `d` really is the distance between `points[i]` and `points[j]`. The divide and conquer answer is then compared with brute force. Distances are compared (not indices), because when two different pairs share the smallest distance, both functions are correct even if they return different pairs.

| Test | What it checks | Result |
|---|---|---|
| `test_handout_example` | The example in the handout gives (1.414..., 0, 5) | Pass |
| `test_random_integer_points` | 500 random inputs of 2 to 50 points on a small 0 to 30 integer grid (many duplicates and ties) | Pass |
| `test_random_float_points` | 500 random inputs of 2 to 50 points with float coordinates | Pass |
| `test_exactly_two_points` | n = 2 returns (5.0, 0, 1) for points (1, 1) and (4, 5) | Pass |
| `test_duplicate_points` | Two identical points give d = 0 and the correct indices (1, 3) | Pass |
| `test_all_points_duplicate` | Ten copies of the same point give d = 0 | Pass |
| `test_vertical_line` | All points have x = 4; answer d = 6 between indices 2 and 3 | Pass |
| `test_vertical_line_random` | 100 random inputs with every point on x = 3 | Pass |
| `test_pair_across_dividing_line` | Closest pair (29, 5) and (31, 5) sits on opposite sides of the split; each half alone has a best of about 10, the real answer is 2 | Pass |
| `test_pair_across_dividing_line_shuffled` | Same points in a different order, so the original indices (1, 5) must still be reported | Pass |
| `test_too_few_points` | Fewer than 2 points raises `ValueError` | Pass |

In total 1,100 random inputs were compared with brute force (500 integer, 500 float, 100 vertical line).

Output (`test_output.txt`):

```
Ran 11 tests in 0.120s

OK
```

---

## 4. Part C: Analysis

### 4.1 Recurrence and Master Method

Let T(n) be the time of the recursive part on n points that are already sorted by x.

- **Divide:** splitting the index list at the middle takes Θ(n).
- **Conquer:** two recursive calls on n/2 points each: 2T(n/2).
- **Combine:** merging the two y-sorted lists is Θ(n). Building the strip is Θ(n). In the strip each point is compared with at most 7 following points, so the strip check is Θ(n).
- **Base case:** n ≤ 3 is solved directly in Θ(1).

So the recurrence is:

```
T(n) = 2T(n/2) + Θ(n),    T(n) = Θ(1) for n ≤ 3
```

**Master Method.** The form is T(n) = aT(n/b) + f(n) with a = 2, b = 2, f(n) = Θ(n).

- n^(log_b a) = n^(log_2 2) = n^1 = n
- f(n) = Θ(n) = Θ(n^(log_b a)), so this is **Case 2**.
- Therefore T(n) = Θ(n^(log_b a) · log n) = **Θ(n log n)**.

The initial sort by x is also Θ(n log n), so the whole of `closest_pair` is Θ(n log n) + Θ(n log n) = **Θ(n log n)**. Brute force checks n(n−1)/2 pairs, so it is **Θ(n²)**.

### 4.2 Timing table

Machine: Intel Core i9-14900HX laptop, Python 3.10.12, run with `python timing.py timing`. Points are random floats in [0, 10⁶]. Divide and conquer time is the best of 3 runs. Brute force runs in a separate process that is stopped after 60 seconds.

**Table 1: running time in seconds**

| n | Brute force (s) | Divide and conquer (s) | Brute ratio T(n)/T(n/2) | D&C ratio T(n)/T(n/2) |
|---:|---:|---:|---:|---:|
| 1,000 | 0.064 | 0.0023 | | |
| 2,000 | 0.256 | 0.0050 | 4.00 | 2.17 |
| 4,000 | 1.033 | 0.0112 | 4.04 | 2.24 |
| 8,000 | 4.095 | 0.0246 | 3.96 | 2.20 |
| 16,000 | 16.610 | 0.0514 | 4.06 | 2.09 |
| 32,000 | > 60 (stopped) | 0.1264 | | 2.46 |
| 64,000 | > 60 (stopped) | 0.2701 | | 2.14 |

When n doubles, a Θ(n²) algorithm should take 4 times as long, and a Θ(n log n) algorithm a little over 2 times as long (for n = 1,000 the expected ratio is 2 × log(2000)/log(1000) ≈ 2.2). The measured ratios are 3.96 to 4.06 for brute force and 2.09 to 2.46 for divide and conquer. At n = 16,000 brute force already takes 16.6 s, so n = 32,000 would need about 4 × 16.6 ≈ 66 s, which is over the 60 s limit, as observed.

At n = 16,000, divide and conquer is about **323 times faster** (16.610 / 0.0514).

### 4.3 Log-log graph

![Figure 1: log-log graph of running time against n](loglog_graph.png)

**Figure 1:** Running time against n on log-log axes. Dashed lines are n² and n log n reference curves starting from the n = 1,000 measurement.

On a log-log graph, a running time of c·n^k is a straight line with slope k. The brute force line has slope 2.0 (log₂(16.610 / 0.064) / 4 ≈ 2.00) and lies on the n² reference line. The divide and conquer line has slope about 1.15 (log₂(0.2701 / 0.0023) / 6 ≈ 1.15), slightly above 1 because of the extra log n factor, and it follows the n log n reference line.

### 4.4 Crossover point

To find where divide and conquer becomes faster, both functions were timed for every n from 2 to 150 (`python timing.py crossover`). Each time is the best of 5 repeats, and each repeat runs the function many times in a loop, because a single call on a few points takes only microseconds.

**Table 2: running time in microseconds around the crossover**

| n | Brute force (µs) | Divide and conquer (µs) | Faster |
|---:|---:|---:|---|
| 2 | 0.36 | 1.13 | Brute |
| 5 | 1.56 | 4.19 | Brute |
| 10 | 6.22 | 10.26 | Brute |
| 15 | 13.53 | 15.93 | Brute |
| 18 | 20.04 | 21.52 | Brute |
| 19 | 22.28 | 23.16 | Brute |
| 20 | 22.23 | 23.41 | Brute |
| **21** | **25.77** | **23.89** | **D&C** |
| 22 | 26.66 | 23.11 | D&C |
| 25 | 37.53 | 29.18 | D&C |
| 30 | 53.34 | 38.79 | D&C |
| 50 | 136.53 | 68.39 | D&C |
| 100 | 546.99 | 153.62 | D&C |

![Figure 2: running time for small n](crossover_graph.png)

**Figure 2:** Running time for n = 2 to 150. The dotted line marks the crossover.

**On my machine, divide and conquer becomes faster than brute force at n = 21**, and it stays faster for every larger n tested (21 to 150). Below n = 21 brute force wins. The full results are in `crossover_results.csv`.

---

## 5. Part D: Critical Reflection

**Did your measured growth match your recurrence?**
Yes. The recurrence T(n) = 2T(n/2) + Θ(n) gives Θ(n log n), and doubling n multiplied the divide and conquer time by 2.09 to 2.46, close to the expected 2.2. The log-log slope was about 1.15, just above 1, which is the log n factor showing. Brute force grew by 3.96 to 4.06 per doubling, a slope of 2.0, exactly Θ(n²). The one outlier is the 2.46 ratio between 16,000 and 32,000. I think this comes from memory effects: the lists no longer fit as well in the CPU cache, and Python's memory allocation costs grow, which the Master Method does not model because it only counts steps.

**Why is brute force faster for small n even though it is Θ(n²)?**
Asymptotic notation hides constant factors. Brute force is two tight loops with one distance calculation each. Divide and conquer has to sort, make recursive calls, slice lists, merge y-sorted lists and build the strip, and all of these cost time in Python. For n = 2 brute force took 0.36 µs against 1.13 µs. Only when n reaches 21 do the n² comparisons cost more than this fixed overhead, so the crossover on my machine is n = 21.

**Which edge case was hardest to get right, and how did testing help?**
All points on one vertical line was the hardest. If the split is made by x value, every point has the same x, so one half can be empty and the recursion never ends. Splitting by the middle index fixes this, and `test_vertical_line_random` checks it on 100 random vertical inputs. Testing also showed that comparing indices with brute force is wrong when two pairs share the smallest distance: on the 0 to 30 integer grid, ties happen often and both functions can be correct while returning different pairs. So the tests compare the distance and then check that the returned indices really give that distance.

---

## 6. Use of AI

Claude (Anthropic) was used as an assistant for this assignment.

- **Code:** Claude helped write `closest.py`, `test_closest.py` and `timing.py` from the assignment specification.
- **Report:** Claude helped draft the text of this report from my test and timing results.
- **Checking:** I checked the code by running it on the handout example (both functions return `(1.414..., 0, 5)`), by running the 11 tests (all pass, 1,100 random inputs compared with brute force), and by checking that the timing ratios match the Θ(n²) and Θ(n log n) analysis.

---

## 7. Files in this folder

| File | Purpose |
|---|---|
| `closest.py` | Part A: `closest_pair_brute` and `closest_pair` |
| `test_closest.py` | Part B: 11 unit tests |
| `timing.py` | Part C: timing, graphs and crossover search |
| `timing_results.csv`, `crossover_results.csv` | Raw timing data |
| `loglog_graph.png`, `crossover_graph.png` | Figures 1 and 2 |
| `test_output.txt`, `timing_output.txt`, `crossover_output.txt` | Console output of each run |
| `Report.md` | This report |
