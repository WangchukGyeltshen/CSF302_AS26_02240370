# CSF302 Lab 05: Sorting Algorithms

**Name:** Wangchuk Gyeltshen
**Student No.:** 02240370

Every function and variable in the code ends in `_370` (the last three digits of my student number).

| File | Contents |
|---|---|
| `quicksort-variants.py` | Q1 |
| `counting-and-radix-sort.py` | Q2 (imports `Merge_Sort_370` from `../Lab1_AS26`) |
| `counting-inversions.py` | Q3 |
| `quicksort_output.txt`, `counting_radix_output.txt`, `inversions_output.txt`, `kendall_output.txt` | Full program output |
| `*.csv`, `*.png` | Result tables and graphs |

---

## Q1: Quicksort Variants

### Implementation

| Variant | Function | Pivot | Partition |
|---|---|---|---|
| Lomuto | `quicksort_lomuto_370` | last element | `a[j] <= pivot` (one comparison per element) |
| Hoare | `quicksort_hoare_370` | middle element, swapped to `lo` first (as in notes 5.3) | two strict scans, `< pivot` and `> pivot` |
| Randomised | `quicksort_randomised_370` | random element, swapped to `hi` | Lomuto |
| Three-way | `quicksort_three_way_370` | first element | splits into `< pivot`, `== pivot`, `> pivot` |

**Q1.7 (smaller side first):** every variant uses a `while` loop. After partitioning it recurses on the smaller part and loops on the larger part. Each recursive call gets at most half the range, so the recursion depth is at most log₂ n ≈ 14 for n = 16,000. Lomuto on sorted input makes 128 million comparisons, yet it never comes close to Python's limit of 1,000 nested calls.

Every result was checked against Python's `sorted()`. All 80 runs were correct.

### Q1.8 Results at n = 16,000

Comparisons (full table for every n in `quicksort_output.txt`):

| Variant | Random | Sorted | Reverse | Duplicates (0 to 9) |
|---|---|---|---|---|
| Lomuto | 261,020 | **127,992,000** | **127,992,000** | **12,860,918** |
| Hoare | 333,911 | 252,884 | 252,883 | 262,370 |
| Randomised | 263,650 | 247,784 | 288,820 | **12,855,724** |
| Three-way | 407,623 | *4,167,211* | **127,992,000** | 94,305 |

Time in seconds:

| Variant | Random | Sorted | Reverse | Duplicates |
|---|---|---|---|---|
| Lomuto | 0.0145 | **7.3307** | **4.9772** | **0.7375** |
| Hoare | 0.0180 | 0.0117 | 0.0141 | 0.0170 |
| Randomised | 0.0179 | 0.0163 | 0.0196 | **0.7518** |
| Three-way | 0.0281 | *0.1908* | **10.3394** | 0.0052 |

Bold = Θ(n²). Italic = partly degraded. For reference, n(n − 1)/2 = 127,992,000 and n log₂ n ≈ 223,500.

![Q1 Comparisons Graph](quicksort_graph_370.png)

### Which variant degrades to Θ(n²), and why

Quicksort is only fast when the pivot splits the range into two parts of similar size. If one part is always empty, each partition removes just one element. That gives (n − 1) + (n − 2) + ... + 1 = n(n − 1)/2 comparisons, which is Θ(n²).

- **Lomuto on sorted and reverse input.** The pivot is the last element, which is the largest (sorted) or the smallest (reverse) value in the range. One side is always empty, giving exactly 127,992,000 = n(n − 1)/2 comparisons.
- **Lomuto and Randomised on duplicates.** Lomuto sends everything `<= pivot` to the left. When many keys equal the pivot, they all go to one side. With only 10 values, each value appears about n/10 times, and each group of equal keys is split one element at a time. That costs about 10 × (n/10)²/2 = n²/20 = 12.8 million comparisons, which matches the measured 12.86 million. A random pivot cannot fix this, because every choice inside a block of equal keys is equally bad.
- **Three-way on reverse input.** The pivot `A[lo]` is the largest value. Every other element is smaller and moves left, in the same order, so the next range again starts with its largest value. Only one comparison is needed per element (`<` is true), giving exactly n(n − 1)/2.
- **Three-way on sorted input (partial).** The pivot `A[lo]` is the smallest value, so the first split is as bad as possible. But every element is swapped to the end, which reorders the rest of the array, so later pivots are better. The count grows about 2.8 times per doubling of n, between n log n (about 2.1 times) and n² (4 times). It is clearly worse than n log n, but not fully quadratic.
- **Hoare never degrades in these tests.** Its pivot is the middle element, which is the exact median of sorted or reverse input. On duplicates, its strict scans stop at keys equal to the pivot and swap them, so equal keys are spread evenly over both sides.
- **Three-way is the best on duplicates (94,305 comparisons).** Each partition puts every copy of the pivot value in its final place at once. With only 10 distinct values, the work is close to linear.
- **On random input all four are Θ(n log n).** Three-way is a little slower because it can use 2 comparisons per element (`<` and then `>`).

---

## Q2: Counting Sort and Radix Sort

### Implementation

- **`counting_sort_by_keys_370(items, keys, k)`** counts each key, turns the counts into prefix sums (the end position of each key), then places items while walking from the **right**. Walking backwards is what makes it stable: the last item with a given key goes to the last slot for that key. `counting_sort_370(arr, k)` uses it to sort plain integers in 0..k, in O(n + k) time and O(n + k) space.
- **`radix_sort_base10_370`** runs the stable counting sort once per decimal digit, least significant digit first, with k = 9.
- **`radix_sort_base256_370`** does the same with one byte per "digit" (`(x >> shift) & 255`, k = 255). 10⁹ needs only 4 byte passes instead of 10 decimal passes.
- **Merge sort** is `Merge_Sort_370` imported directly from `Lab1_AS26/Lab1_Q2_Bubble_Sort_AND_Merge_Sort.py`.

### Q2.7 Stability

```
Input : [(0, 0), (2, 1), (4, 2), (4, 3), (2, 4), (0, 5), (2, 6), (4, 7), (4, 8), (1, 9), (4, 10), (0, 11)]
Output: [(0, 0), (0, 5), (0, 11), (1, 9), (2, 1), (2, 4), (2, 6), (4, 2), (4, 3), (4, 7), (4, 8), (4, 10)]
  key 0: original indices [0, 5, 11]
  key 1: original indices [9]
  key 2: original indices [1, 4, 6]
  key 4: original indices [2, 3, 7, 8, 10]

100,000 pairs, keys 0..50: equal keys stay in original order -> True
Matches Python's stable sorted(): True
```

Within every key the original indices are still in increasing order, so equal keys kept their input order. This is what radix sort depends on. Without it, sorting on a later digit would undo the order from the earlier digits.

### Q2.4 n = 100,000, vary k (seconds)

| k | Counting | Radix 10 | Radix 256 | Merge (Lab 1) |
|---|---|---|---|---|
| 10 | **0.0128** | 0.0268 | 0.0150 | 0.1618 |
| 10³ | **0.0120** | 0.0524 | 0.0299 | 0.1680 |
| 10⁵ | **0.0193** | 0.0802 | 0.0411 | 0.1710 |
| 10⁷ | 0.5199 | 0.0911 | **0.0420** | 0.1761 |

![Q2.4 Graph](counting_vary_k_370.png)

### Q2.5 k = 10⁹, vary n (seconds)

| n | Radix 10 | Radix 256 | Merge (Lab 1) |
|---|---|---|---|
| 10,000 | 0.0099 | **0.0049** | 0.0142 |
| 20,000 | 0.0221 | **0.0105** | 0.0288 |
| 50,000 | 0.0552 | **0.0264** | 0.0828 |
| 100,000 | 0.1158 | **0.0507** | 0.1699 |
| 200,000 | 0.2443 | **0.1130** | 0.3529 |
| 500,000 | 0.8034 | **0.3900** | 0.9590 |
| 1,000,000 | 1.9193 | **0.8312** | 2.3149 |

Counting sort is left out here: with k = 10⁹ it would need a list of a billion counters (about 8 GB).

![Q2.5 Graph](radix_vary_n_370.png)

### When the linear-time sorts win and when they lose

**Counting sort** costs O(n + k). While k is no bigger than n (k ≤ 10⁵), the n part dominates and counting sort was the fastest method, up to 14 times faster than merge sort. At k = 10⁷, k is 100 times larger than n. Most of the time then goes into creating and scanning 10 million mostly empty counters, so it became 3 times **slower** than merge sort. Counting sort only wins when k = O(n).

**Radix sort** costs O(d(n + b)), where b is the base and d is the number of digits in k. It does not care how large k is, only how many digits k has. Going from k = 10 to 10⁷ only raised radix-256 from 1 to 3 passes. For k = 10⁹ both radix sorts grew linearly with n and beat merge sort at every size. Base 256 was about 2.8 times faster than merge sort, because it needs only 4 passes against 10 for base 10. Base 10 was only 1.2 times faster than merge sort, because 10 passes come close to merge sort's log₂ n ≈ 20 levels.

**The linear sorts lose when:**
- k is much larger than n (counting sort, as seen at k = 10⁷)
- keys have many digits for the chosen base, so d × (n + b) passes cost more than n log n
- n is small, so the fixed cost of the count arrays outweighs the savings
- keys are not small non-negative integers (strings, floats or objects need a mapping to integers first), or memory is tight, since both use O(n + k) or O(n + b) extra space

Merge sort works for any comparable keys with no limit on their range. Its time hardly changed with k (0.162 to 0.176 s), since it only compares values and never uses them as array positions.

---

## Q3: Counting Inversions

An inversion is a pair of positions i < j with a[i] > a[j]. It measures how far an array is from being sorted.

### Implementation

- **`brute_force_inversions_370`** checks every pair (i, j): Θ(n²). It checks the clock before each row and returns `None` once 60 seconds have passed.
- **`sort_and_count_370`** sorts each half recursively and counts inversions inside each half, then counts the pairs that cross the halves while merging. When an element from the right half is taken before the remaining elements of the left half, it forms an inversion with every one of them, so `len(left) - i` is added in one step. Total cost: Θ(n log n).

### Q3.3 Verification

```
[4, 3, 2, 1]       expected 6: brute 6, merge 6 -> OK
[2, 4, 1, 3, 5]    expected 3: brute 3, merge 3 -> OK
[1, 3, 0, 4, 2]    expected 4: brute 4, merge 4 -> OK
[5, 5, 5]          expected 0: brute 0, merge 0 -> OK   (equal values are not inversions)
    n | brute force       merge | match
   10 |          19          19 | YES
  100 |       2,399       2,399 | YES
  500 |      65,835      65,835 | YES
 1000 |     250,843     250,843 | YES
 2000 |     982,026     982,026 | YES

24 random arrays (3 per size): all match = True
```

### Q3.4 Timing

| n | Brute force (s) | Merge count (s) | Inversions |
|---|---|---|---|
| 1,000 | 0.0135 | 0.0015 | 247,065 |
| 2,000 | 0.0550 | 0.0030 | 1,020,127 |
| 5,000 | 0.3513 | 0.0077 | 6,308,202 |
| 10,000 | 1.3992 | 0.0173 | 25,060,412 |
| 20,000 | 5.5473 | 0.0328 | 100,058,876 |
| 50,000 | 36.2232 | 0.0989 | 627,786,555 |
| 100,000 | > 60, stopped | 0.2093 | 2,506,427,555 |
| 200,000 | skipped | 0.4050 | 10,020,881,929 |
| 500,000 | skipped | 1.1419 | 62,542,613,551 |
| 1,000,000 | skipped | 2.4258 | 249,984,479,771 |

![Q3.4 Graph](inversions_timing_370.png)

Brute force grew about 4 times each time n doubled (1.40 s, then 5.55 s), as expected for Θ(n²). It went past 60 seconds at n = 100,000, so it was stopped and the larger sizes were skipped. At that rate, n = 1,000,000 would take about 36.2 × 20² ≈ 14,500 s, or 4 hours. The merge-based count handled all one million values in 2.4 s and grew only slightly faster than n. A random array has about n²/4 inversions (250 billion for n = 10⁶). Brute force has to look at every pair to count them, while merge sort counts whole groups of crossing pairs in one step.

### Q3.5 Kendall tau distance

The Kendall tau distance between two rankings is the number of pairs the two users order differently. `kendall_tau_distance_370` writes User 1's list as positions in User 2's list and counts the inversions in that sequence with `sort_and_count_370`. The program first checks itself against the worked example in notes 5.7 (expected distance 4, τ = 0.2). It then reads the two rankings from the keyboard as the movie numbers 1 to 10, best first. Invalid input is rejected and asked for again.

Sample run (`kendall_output.txt`):

```
Notes example <A,B,C,D,E> vs <C,A,E,B,D>: sequence [1, 3, 0, 4, 2], distance 4, tau 0.2

User 1, enter your ranking (best to worst): 4 5 1 8 3 2 7 6 9 10
User 2, enter your ranking (best to worst): 1 2 3
  Please enter each number from 1 to 10 exactly once.
User 2, enter your ranking (best to worst): 5 4 1 3 8 7 2 6 10 9

User 1: The Matrix, Interstellar, Inception, The Godfather, Avatar, Titanic, Spirited Away, Parasite, Coco, Up
User 2: Interstellar, The Matrix, Inception, Avatar, The Godfather, Spirited Away, Titanic, Parasite, Up, Coco
User 1's list written as positions in User 2's list: [1, 0, 2, 4, 3, 6, 5, 7, 9, 8]

Kendall tau distance = 4 out of 45 pairs ranked differently
Similarity           = 91.1% of pairs agree
Kendall tau (tau)    = 0.822  (1 = same, -1 = reversed)
```

The users disagree on only 4 of the 45 possible pairs, each time on two neighbouring movies (for example The Matrix vs Interstellar), so their tastes are very similar (τ = 0.822). Identical rankings would give distance 0 and τ = 1. Fully reversed rankings would give distance 45 and τ = −1.
