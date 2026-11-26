# CSF302 Assignment 4: Booking the Hall

**Name:** Wangchuk Gyeltshen
**Student number:** 02240370
**Module:** CSF302 Design and Analysis of Algorithms

---

## 1. Problem

A community hall in Paro is rented for weddings, workshops and Losar gatherings. Each request is (start, finish, fee), and only one event can use the hall at a time. Two requests fit together if one finishes no later than the other starts. The manager accepts the request that ends earliest if it fits, and wants to know whether this earns the most money. Every function returns `(total_fee, chosen)`, where `chosen` lists the original indices of the accepted requests in increasing order. All variable names in the code carry the suffix `_370` (from student number 02240370).

```
requests = [(9, 12, 3000), (10, 16, 8000), (13, 17, 4000), (12, 14, 2500), (16, 18, 2000)]
greedy_earliest_finish(requests) -> (7500,  [0, 3, 4])
greedy_highest_fee(requests)     -> (10000, [1, 4])
best_schedule(requests)          -> (10000, [1, 4])
brute_force(requests)            -> (10000, [1, 4])
```

## 2. Part A: Implementation (`booking.py`)

- **`greedy_earliest_finish`:** sorts by finish time (ties by start) and accepts each request whose start is no earlier than the finish of the last accepted request.
- **`greedy_highest_fee`:** sorts by fee, highest first (ties by earlier finish), and accepts each request that fits with every request already accepted.
- **`best_schedule`:** dynamic programming (weighted interval scheduling).
  1. Sort the requests by finish time and number them 1 to n.
  2. Find p(j), the last request i < j with finish_i ≤ start_j, with a binary search (`bisect_right`) on the sorted finish times.
  3. Fill the table: OPT(0) = 0 and OPT(j) = max(OPT(j − 1), fee_j + OPT(p(j))).
  4. Reconstruct from OPT(n): if fee_j + OPT(p(j)) > OPT(j − 1), request j is taken and the walk jumps to p(j); otherwise it moves to j − 1.
- **`brute_force`:** tries every subset (n ≤ 15), sorts each subset by start, checks that each request finishes no later than the next one starts, and keeps the highest total.

Requests with start > finish or a negative fee raise `ValueError`.

## 3. Part B: Testing (`test_booking.py`)

Run with `python -m unittest test_booking -v`. A helper checks that every answer is valid: indices sorted and unique, no two chosen requests overlap, and the total equals the sum of their fees.

| Test | What it checks | Result |
|---|---|---|
| `test_handout_example` | The handout example gives (7500, [0, 3, 4]) and (10000, [1, 4]) | Pass |
| `test_dp_matches_brute_force` | **1,000** random inputs of 0 to 10 requests: `best_schedule` total = `brute_force` total | Pass |
| `test_greedy_results_are_valid_and_never_above_optimum` | 500 random inputs: both greedy answers are valid and never beat the optimum | Pass |
| `test_no_requests` | All four functions return (0, []) | Pass |
| `test_one_request` | All four return (5000, [0]) | Pass |
| `test_all_overlapping` | Four requests that all cover hour 10 to 11: only one is accepted, the optimum is (6000, [2]) | Pass |
| `test_none_overlapping` | All four requests are accepted by every function: (7000, [0, 1, 2, 3]) | Pass |
| `test_back_to_back` | 8 to 10, 10 to 12, 12 to 14, 14 to 18 all fit: (9500, [0, 1, 2, 3]) | Pass |
| `test_zero_fee_and_zero_length` | A zero-length, zero-fee request does not break the DP | Pass |
| `test_equal_fees_greedy_earliest_finish_is_optimal` | **1,000** random inputs (0 to 12 requests) with every fee Nu 1,000: greedy total = brute force total | Pass |
| `test_counterexample_earliest_finish`, `test_counterexample_highest_fee` | The Part C counterexamples | Pass |
| `test_bad_input` | start > finish, and brute force with n > 15, raise `ValueError` | Pass |

Output: `Ran 13 tests ... OK` (see `test_output.txt`).

## 4. Part C: Analysis

### 4.1 Counterexamples

**Table 1: greedy earliest finish fails**

| Index | Start | Finish | Fee (Nu) |
|---:|---:|---:|---:|
| 0 | 9 | 11 | 1,000 |
| 1 | 10 | 18 | 20,000 |

Earliest finish accepts request 0 (it ends at 11), and then request 1 overlaps, so it earns **Nu 1,000**. The optimum is request 1 alone, **Nu 20,000**. The rule fails because it never looks at the fee. Finishing early only maximises the *number* of events, and a short cheap event can block a long expensive one. By raising the second fee, the ratio can be made as small as we like.

**Table 2: greedy highest fee fails**

| Index | Start | Finish | Fee (Nu) |
|---:|---:|---:|---:|
| 0 | 8 | 18 | 10,000 |
| 1 | 8 | 13 | 6,000 |
| 2 | 13 | 18 | 6,000 |

Highest fee accepts request 0 (Nu 10,000), which blocks the whole day, so it earns **Nu 10,000**. The optimum is requests 1 and 2 back to back, **Nu 12,000**. The rule fails because it never looks at how much time a request uses. One large booking can push out several smaller ones that together pay more.

### 4.2 Why the DP recurrence is correct (optimal substructure)

Sort the requests by finish time and let OPT(j) be the best total using only requests 1 to j. Look at an optimal schedule S for requests 1 to j. There are only two cases.

1. **Request j is not in S.** Then S uses only requests 1 to j − 1, so its value is OPT(j − 1). It cannot be better than OPT(j − 1), because OPT(j − 1) is the best possible for those requests.
2. **Request j is in S.** Every other request in S must finish no later than start_j. Because requests are sorted by finish time, those are exactly requests 1 to p(j). Requests p(j) + 1 to j − 1 finish after start_j, so they overlap j. The rest of S must be an optimal schedule of 1 to p(j). If it were not, we could swap in a better one, which still fits before j, and get a total higher than S. That is impossible. So the value is fee_j + OPT(p(j)).

The optimum must be one of these two cases, so OPT(j) = max(OPT(j − 1), fee_j + OPT(p(j))). Each OPT(j) depends only on smaller indices, so filling the table from j = 1 to n computes every value correctly, and OPT(n) is the answer. Testing confirmed this on 1,000 random inputs, where the DP always matched brute force.

### 4.3 Revenue ratios on 1,000 random inputs of 50 requests

Each input has 50 requests during one week (start hour 0 to 156), lasting 1 to 12 hours, with fees from Nu 1,000 to Nu 20,000 in steps of Nu 500 (`python analysis.py`, seed 370). The ratio is greedy revenue / optimal revenue from `best_schedule`.

**Table 3: greedy revenue / optimal revenue**

| Rule | Average ratio | Worst ratio | Optimal in 1,000 inputs of 50 | Optimal in 500 small inputs (0 to 10) |
|---|---:|---:|---:|---:|
| Earliest finish (manager's rule) | **0.834** | **0.491** | 1 | 341 (68.2%) |
| Highest fee | **0.947** | **0.763** | 120 | 493 (98.6%) |

![Figure 1](ratio_histogram.png)

**Figure 1:** Distribution of the ratio for both rules over 1,000 inputs. Dashed lines are the averages.

The manager's rule earned on average 16.6% less than the optimum, and in the worst input less than half (49.1%). It found the optimum in only 1 of the 1,000 inputs. Highest fee did better here (5.3% loss on average, 76.3% at worst), but it was still optimal in only 12% of inputs.

### 4.4 Time complexity

**Table 4: complexity of each function (n requests)**

| Function | Time | Why |
|---|---|---|
| `greedy_earliest_finish` | **Θ(n log n)** | Sort Θ(n log n), then one Θ(n) pass |
| `greedy_highest_fee` | **O(n²)** | Sort Θ(n log n), then each request is checked against up to n accepted requests |
| `best_schedule` | **Θ(n log n)** | Sort Θ(n log n), n binary searches for p(j) Θ(n log n), table Θ(n), reconstruction O(n); Θ(n) extra space |
| `brute_force` | **Θ(2ⁿ · n log n)** | 2ⁿ subsets, each sorted and checked in O(n log n) |

---

## 5. Part D: Critical Reflection

**What does passing tests say about proving correctness?**
Both greedy rules looked fine on some tests. Highest fee was optimal on 493 of 500 small random inputs (98.6%) and also gave the right answer on the handout example. If I had stopped there, I could have believed it was correct. The two-request and three-request counterexamples show it is wrong. Testing can only show that a rule works on the inputs I tried. It can show an algorithm is wrong with one counterexample, but it can never show it is right for all inputs. For that I need a proof, like the optimal substructure argument for the DP. Testing is still useful: it found the counterexamples, and 1,000 brute force comparisons gave me confidence the DP was implemented correctly.

**Should the manager keep the simple rule?**
No. On my 1,000 inputs of 50 requests, earliest finish earned on average only 83.4% of the possible revenue, and as little as 49.1% in the worst case. It was optimal only once. If the hall earns, for example, Nu 100,000 a week from the best schedule, the simple rule gives up about Nu 16,600 a week on average. The DP is also Θ(n log n), the same order as the greedy rule, so it costs almost nothing more to run. The manager should use `best_schedule`.

**Why does greedy work when all fees are equal but fail when fees differ?**
When all fees are equal, maximising revenue is the same as maximising the number of events. Earliest finish is optimal for that: the request that finishes first leaves the most time for everything after it, so swapping it into any optimal schedule never makes the schedule worse (the exchange argument). My 1,000 equal-fee tests always matched brute force. When fees differ, more events do not mean more money. The request that finishes first may be cheap and block an expensive one, as in Table 1, so the exchange can lower the total and the greedy choice is no longer safe.

---

## 6. Use of AI

Claude (Anthropic) was used as an assistant for this assignment.

- **Code:** Claude helped write `booking.py`, `test_booking.py` and `analysis.py` from the assignment specification.
- **Checking:** Claude did not claim that either greedy rule was optimal for different fees. I checked every function on the handout example, compared the DP with brute force on 1,000 random inputs, and confirmed both counterexamples by running them (13 tests, all pass).

## 7. Files in this folder

| File | Purpose |
|---|---|
| `booking.py` | Part A: the two greedy rules, the DP and brute force |
| `test_booking.py` | Part B: 13 unit tests |
| `analysis.py` | Part C: revenue ratios and histogram |
| `ratio_results.csv`, `ratio_summary.csv` | Raw ratio results for all 1,000 inputs, and the summary |
| `ratio_histogram.png` | Figure 1 |
| `test_output.txt`, `analysis_output.txt` | Console output of each run |
