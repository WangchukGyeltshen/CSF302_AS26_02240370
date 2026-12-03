# CSF302 Lab 07: Greedy and Randomized Algorithms

**Name:** Wangchuk Gyeltshen
**Student No.:** 02240370

Every function, class and variable in the code ends in `370` (the last three digits of my student number).

| File | Contents |
|---|---|
| `activity-knapsack.py`, `activities.txt` | Q1 (any activity file can be passed as an argument) |
| `huffman.py`, `text_english.txt`, `text_dna.txt`, `text_code.txt` | Q2 (any text files can be passed as arguments) |
| `graphs.py`, `graph.txt`, `negative_graph.txt` | Q3 (`python graphs.py dijkstra FILE SOURCE` for any graph) |
| `randomized.py` | Q4 |
| `*_output.txt`, `quickselect_timing_370.csv/.png` | Program output, data and graph |

**Greedy vs randomized:** a greedy algorithm makes the choice that looks best right now and never goes back. It is fast, but only correct for problems with the right structure. A randomized algorithm uses random choices, either to be fast on average for every input (quickselect) or to give an answer that is almost certainly right (Miller–Rabin).

---

## Q1: Activity Selection and Knapsack

### Q1.1 Earliest finish time

`read_activities_370` reads one `start finish` pair per line. `greedy_select_370(activities, key)` sorts by the chosen rule and keeps each activity that does not overlap anything already kept. Activities are half-open, so one may start exactly when another finishes. With `key = finish`, this is the earliest-finish rule.

```
Activities (start, finish): [(1, 4), (3, 5), (0, 6), (5, 7), (3, 9), (5, 9), (6, 10), (8, 11), (8, 12), (2, 14), (12, 16)]
Selected 4: [(1, 4), (5, 7), (8, 11), (12, 16)]
```

Finishing as early as possible leaves the most time for the remaining activities, so this rule always gives a maximum-size set.

### Q1.2 Earliest start and shortest duration

20,000 random inputs (2 to 7 activities each) were tested with each rule:

| Rule | Worse than earliest finish | Smallest bad input found | Rule picks | Earliest finish picks |
|---|---|---|---|---|
| Earliest start | 2,792 of 20,000 (14.0%) | (2, 9), (3, 6), (8, 11) | (2, 9) | (3, 6), (8, 11) |
| Shortest duration | 417 of 20,000 (2.1%) | (2, 9), (8, 14), (12, 18) | (8, 14) | (2, 9), (12, 18) |

- **Earliest start fails** when the activity that starts first is long. (2, 9) starts first but covers the time of both other activities.
- **Shortest duration fails** when a short activity sits across the gap between two longer ones that fit together. (8, 14) is the shortest, but it overlaps both (2, 9) and (12, 18), which do not overlap each other.

Shortest duration fails far less often than earliest start, but neither rule is safe. Earliest finish never lost a single test.

### Q1.3 Fractional knapsack (CLRS example, W = 50)

`fractional_knapsack_370` sorts items by value/weight, highest first, and takes as much of each as fits. Only the last item may be taken in part.

```
  item 1 (value 60, weight 10, ratio 6): take 100%
  item 2 (value 100, weight 20, ratio 5): take 100%
  item 3 (value 120, weight 30, ratio 4): take 67%
  Fractional total = 240
```

### Q1.4 The same rule on 0/1 knapsack vs DP

`greedy_01_knapsack_370` uses the same ratio order, but each item is taken whole or skipped. `dp_01_knapsack_370` finds the true optimum: `best[w]` is the most value for weight limit w, and the w loop runs downwards so each item is used once (O(nW)).

On the CLRS example the greedy gets 160 (items 1 and 2), but the optimum is 220 (items 2 and 3).

Results over 10,000 random inputs (2 to 12 items, values 1 to 60, weights 1 to 30, W 10 to 80):

```
Greedy was below the optimum in 2,215 of 10,000 inputs (22.1%)
Average greedy / optimal = 0.9742
Worst greedy / optimal   = 0.2353
  Worst input: W = 20, items (value, weight) = [(17, 20), (4, 2), (3, 23), (5, 26)]
  Greedy = 4, DP optimum = 17
```

**Worst ratio found: 0.2353.** In that input, (4, 2) has the best ratio (2 per unit), so the greedy takes it first. That leaves 18 units of room, and the 17-value item (weight 20) no longer fits.

Random testing only finds bad cases by chance, and the ratio can be made as small as you like. With items (2, 1) and (W, W) and capacity W, the greedy takes (2, 1) and then cannot fit the big item:

```
  W =   10: greedy = 2, optimum = 10, ratio = 0.2000
  W =  100: greedy = 2, optimum = 100, ratio = 0.0200
  W = 1000: greedy = 2, optimum = 1000, ratio = 0.0020
```

The ratio rule is optimal for fractional knapsack, because leftover room can always be filled with part of the next item. In 0/1 knapsack, items cannot be split, so a high-ratio item can waste room that a better combination would use.

---

## Q2: Huffman Coding

### Implementation

- **Q2.1 `build_huffman_tree_370`:** puts every character on a `heapq` min-heap as `(frequency, tiebreak, node)`, then repeatedly pops the two least frequent trees and pushes their merge. The tiebreak number comes from `itertools.count()`. It stops `heapq` from trying to compare two nodes when frequencies are equal.
- **Q2.2 `assign_codes_370`:** walks the tree (left = 0, right = 1). A character's code is its path from the root. A file with one distinct character gets the code `0`.
- **Q2.3 `encode_370` / `decode_370`:** encoding joins the codes into one bit string. Decoding walks down the tree bit by bit and outputs a character at each leaf. This works because no code is the start of another code.

### Q2.2 Code table for `text_english.txt` (first 15 rows)

```
  symbol    freq code length  code
   space     217           3  110
       e     121           3  000
       t     103           4  1110
       a      91           4  1010
       o      84           4  1001
       n      82           4  1000
       s      81           4  0111
       r      69           4  0101
       h      60           5  11111
       i      60           4  0010
       l      46           5  10110
       c      34           5  01001
       d      33           5  01000
       m      31           5  00110
       g      30           6  111101
       ...
       q       1          10  0110110011
```

The full tables for all three files are in `huffman_output.txt`. Common characters get short codes (space and `e`: 3 bits), and rare ones get long codes (`q`: 10 bits).

### Q2.3 and Q2.4 Results

| File | Characters | Distinct | 8-bit fixed (bits) | Huffman (bits) | Ratio | Bits per char | Decoded = original |
|---|---|---|---|---|---|---|---|
| `text_english.txt` (English prose) | 1,325 | 42 | 10,600 | 5,764 | 0.544 | 4.350 | True |
| `text_dna.txt` (A, C, G, T + newlines) | 3,050 | 5 | 24,400 | 6,757 | 0.277 | 2.215 | True |
| `text_code.txt` (Python source) | 9,112 | 76 | 72,896 | 44,222 | 0.607 | 4.853 | True |

Ratio = Huffman bits ÷ 8-bit fixed-length bits, so lower is better. The ratio does not include the space needed to store the code table, which a real compressed file would also have to save.

Decoding gave back the exact original text for every file. How well Huffman compresses depends on how many different characters a file uses and how uneven their frequencies are:
- **DNA** uses only 5 symbols, so it needs about 2.2 bits per character, a 72.3% saving. The codes are 2 bits for T, A and G and 3 bits for C and the newline.
- **English** uses 42 symbols, with a few very common ones (space, e, t), so it averages 4.35 bits, a 45.6% saving.
- **Python code** saves the least (39.3%). It uses the most symbols (76: upper and lower case, digits, brackets, underscores) and they are spread more evenly. Even so, it still beats 8 bits per character easily.

---

## Q3: Shortest Paths and Minimum Spanning Trees

### Q3.1 Dijkstra with a binary heap

`read_graph_370` reads `u v weight` lines into an adjacency list. `dijkstra_370` always takes the closest unfinished vertex from a `heapq` heap and marks it finished, then updates the distances of its neighbours. Outdated heap entries are skipped when popped. `prev` records each vertex's previous vertex so the path can be printed. On `graph.txt` (the CLRS example plus an extra vertex u that nothing points to), from source s:

```
  vertex  distance  path
       s         0  s
       t         8  s -> y -> t
       u       inf  unreachable
       x         9  s -> y -> t -> x
       y         5  s -> y
       z         7  s -> y -> z
```

### Q3.2 Kruskal and Prim

- **`kruskal_370`:** sorts all edges by weight and adds each one unless it would make a cycle. `UnionFind370` checks for cycles. Two vertices are already connected if `find` returns the same root for both. It uses **path compression** (each `find` points every node it passes straight at the root) and **union by rank** (the shorter tree goes under the taller one), so each operation is almost constant time. Kruskal stops once V − 1 edges are chosen.
- **`prim_370`:** grows one tree from vertex 0. A heap holds `(edge weight, vertex)` for edges leaving the tree, and each step adds the cheapest one. Entries for vertices already in the tree are skipped when popped (lazy deletion).

### Q3.3 Both give the same total weight

```
    V      E |   Kruskal      Prim | same
    5      7 |     1,495     1,495 | YES
   10     20 |     2,874     2,874 | YES
   20     50 |     3,665     3,665 | YES
   50    100 |    15,000    15,000 | YES
  100    400 |    15,876    15,876 | YES
  200   1000 |    23,819    23,819 | YES
  500   5000 |    32,372    32,372 | YES
 1000   3000 |   188,084   188,084 | YES

24 random graphs (3 per size): all totals equal = True
```

Each random graph starts from a random spanning tree, so it is always connected, and then gets extra random edges.

### Q3.4 Timing, V = 1,000 (average of 5 runs)

| Graph | E | Kruskal (s) | Prim (s) | Prim + building adjacency list (s) |
|---|---|---|---|---|
| Sparse (E = 3V) | 3,000 | 0.0012 | 0.0011 | 0.0016 |
| Dense (E = V²/4) | 250,000 | **0.0607** | 0.0927 | 0.1580 |

Kruskal needed only 2,721 of 3,000 sorted edges (90.7%) on the sparse graph, and only 3,713 of 250,000 (1.5%) on the dense graph.

**Sparse graph: a tie.** With a heap, both are O(E log V), and with only 3,000 edges both finish in about 1 ms. Prim's own loop was slightly faster, but it needs an adjacency list first. Counting that, Kruskal was a little ahead, since it works straight from the edge list.

**Dense graph: Kruskal won (0.061 s vs 0.093 s, or 0.158 s for Prim with its adjacency list).** In theory, both are O(E log V) here. The difference comes from two practical effects:
1. Kruskal's main cost is sorting the edges, which Python's built-in `sorted()` does in fast C code. After sorting, it only had to check the first 1.5% of edges before it had V − 1 tree edges and stopped.
2. Prim, with lazy deletion, pushes every edge to a vertex outside the tree each time it adds a vertex. In a dense graph that means hundreds of thousands of `heappush`/`heappop` calls run by Python code.

For a truly dense graph, the notes say array-based Prim (O(V²), no heap) is the asymptotically best choice, because every edge has to be read anyway. Between the two heap-based versions tested here, Kruskal won on the dense graph.

### Q3.5 One negative edge breaks Dijkstra

`negative_graph.txt`: A→B 2, A→C 3, **C→B −2**, B→D 1. Source A.

```
Dijkstra:                          Bellman-Ford (correct answer):
  vertex  distance  path             vertex  distance  path
       A         0  A                     A         0  A
       B         2  A -> B                B         1  A -> C -> B
       C         3  A -> C                C         3  A -> C
       D         3  A -> B -> D           D         2  A -> C -> B -> D

Vertices where Dijkstra is wrong: B, D
```

Dijkstra pops B with distance 2 before C (distance 3) and marks B finished. That is safe only if no later path can be shorter. With non-negative weights, any path through C costs at least 3. Here, the −2 edge makes A → C → B cost 3 − 2 = 1. Since B is already finished, the better path is never used, and D's distance (based on B) is wrong too. Bellman–Ford checks every edge V − 1 times and does not finish vertices early, so it finds the correct distances.

---

## Q4: Randomized Algorithms

### Q4.1 Randomized quickselect

`quickselect_370(a, k)` finds the k-th smallest element (k from 0). It picks a random pivot, partitions the list Lomuto-style, then keeps only the side that contains position k and repeats. Each step throws away about half of what is left on average, so the expected work is n + n/2 + n/4 + ..., which is O(n). Sorting the whole list costs O(n log n).

Median (k = n/2), average of 3 runs:

| n | Quickselect (s) | `sorted(a)[k]` (s) | Comparisons | Comparisons / n | Same answer |
|---|---|---|---|---|---|
| 10,000 | 0.0012 | 0.0007 | 29,527 | 2.95 | YES |
| 20,000 | 0.0040 | 0.0016 | 95,970 | 4.80 | YES |
| 50,000 | 0.0057 | 0.0047 | 150,447 | 3.01 | YES |
| 100,000 | 0.0151 | 0.0095 | 340,430 | 3.40 | YES |
| 200,000 | 0.0213 | 0.0211 | 555,203 | 2.78 | YES |
| 500,000 | 0.0519 | 0.0605 | 1,421,939 | 2.84 | YES |
| 1,000,000 | 0.1499 | 0.1285 | 3,286,623 | 3.29 | YES |

![Q4.1 Graph](quickselect_timing_370.png)

The comparison count stayed close to 3n at every size, which shows quickselect really is linear. The expected value for the median is about 3.4n. At n = 20,000 it was 4.8n because of some unlucky random pivots. Sorting needs about n log₂ n comparisons, which is 20n at n = 10⁶.

Even so, the measured times are about the same: quickselect won at 200,000 and 500,000 and lost at the other sizes. The reason is that Python's `sorted()` is written in C, so each of its comparisons is far cheaper than one step of a Python loop. Quickselect does about 7 times fewer comparisons, but each costs much more, so the two roughly cancel out. Written in the same language, quickselect would win clearly, and the gap would grow with n.

### Q4.2 Miller–Rabin vs trial division

- **`miller_rabin_370(n, rounds=20)`** writes n − 1 = 2ˢ·d with d odd. In each round it picks a random base a in [2, n − 2] and checks a^d, a^(2d), ... mod n using fast modular exponentiation (`pow`, from Lab 4). A prime always passes. A composite fails as soon as a round picks a "witness" base.
- **`trial_division_370(n)`** tries every odd divisor up to √n. It is always correct but takes O(√n) steps, up to about 500,000 for a 12-digit number.

On 20 random 12-digit numbers, both methods agreed on all 20 (19 composite, 1 prime):

```
              n | Miller-Rabin    MR (s) | trial div    TD (s) | agree
483,638,243,773 |    composite  0.000012 | composite  0.000407 | YES
637,158,199,441 |        prime  0.000081 |     prime  0.017454 | YES
440,938,848,643 |    composite  0.000019 | composite  0.000711 | YES
   ... (17 more composites, all YES)
Totals: Miller-Rabin 0.0002 s, trial division 0.0186 s, all agree = True
```

Most random numbers have a small factor (half are even), so trial division often stops almost at once. Its worst case is a prime, where it has to try every divisor. The one prime took 0.0175 s with trial division and 0.00008 s with Miller–Rabin, about 215 times faster. Five extra random 12-digit primes confirmed this: 0.0836 s against 0.0005 s in total, with all answers agreeing. Each extra digit multiplies trial division's time by about 3.2 (√10), while Miller–Rabin's time grows only with the number of digits.

### Q4.3 One round on the Carmichael number 561

561 = 3 × 11 × 17 is a Carmichael number. It fools the simpler Fermat test (a⁵⁶⁰ ≡ 1 mod 561) for every base coprime to 561, which the program confirmed.

```
Answered 'prime'     : 12 of 1,000 (1.2%)
Answered 'composite' : 988 of 1,000

Bases in [2, 559] that make one round say 'prime' (strong liars): 8 of 558
  [50, 101, 103, 256, 305, 458, 460, 511]
Exact chance of 'prime' in one round = 8/558 = 1.43%  (expected about 14 of 1,000)
```

**One-round Miller–Rabin answered "prime" 12 times out of 1,000 (1.2%).** To check this, the program tried every possible base and found exactly 8 "strong liars" (bases that make the test wrongly say prime) out of 558. That predicts 1.43%, or about 14 in 1,000, and 12 is close to that.

The theory only promises that a composite fools one round at most 1/4 of the time. For 561 the real rate is far lower. Repeating the test with independent random bases multiplies these small chances together: with 20 rounds, the chance of calling 561 prime is (8/558)²⁰ ≈ 10⁻³⁷. This is why Miller–Rabin, unlike the Fermat test, is safe to use on Carmichael numbers.
