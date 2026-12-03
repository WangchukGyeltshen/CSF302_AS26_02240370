"""
CSF302 Lab 7 - Q1: Activity Selection and Knapsack
Student: Wangchuk Gyeltshen (02240370)

Usage:
    python activity-knapsack.py                  uses activities.txt
    python activity-knapsack.py my_file.txt      one "start finish" pair per line
"""
import random
import sys

STUDENT_ID_370 = "02240370"


# ---------------------------------------------------------------
# Q1.1 Activity selection, earliest finish time first
# ---------------------------------------------------------------
def read_activities_370(path_370):
    """Each non-empty line: start finish. Lines starting with # are comments."""
    activities_370 = []
    with open(path_370, encoding="utf-8") as f_370:
        for line_370 in f_370:
            line_370 = line_370.strip()
            if not line_370 or line_370.startswith("#"):
                continue
            start_370, finish_370 = map(int, line_370.replace(",", " ").split())
            if finish_370 < start_370:
                raise ValueError(f"finish before start: {line_370}")
            activities_370.append((start_370, finish_370))
    return activities_370


def overlaps_370(a_370, b_370):
    """Half-open intervals [start, finish): touching at an end point is allowed."""
    return a_370[0] < b_370[1] and b_370[0] < a_370[1]


def greedy_select_370(activities_370, key_370):
    """Sort by the chosen rule, then keep each activity that does not overlap
    any activity already kept. Returns the chosen pairs in time order.
    (For earliest finish, checking only the last kept activity would be enough,
    but the other rules do not visit activities in time order.)"""
    chosen_370 = []
    for act_370 in sorted(activities_370, key=key_370):
        if not any(overlaps_370(act_370, c_370) for c_370 in chosen_370):
            chosen_370.append(act_370)
    return sorted(chosen_370)


def earliest_finish_370(acts_370):
    return greedy_select_370(acts_370, key_370=lambda a: a[1])


# ---------------------------------------------------------------
# Q1.2 Two other greedy rules
# ---------------------------------------------------------------
def earliest_start_370(acts_370):
    return greedy_select_370(acts_370, key_370=lambda a: a[0])


def shortest_duration_370(acts_370):
    return greedy_select_370(acts_370, key_370=lambda a: a[1] - a[0])


def find_counterexample_370(rule_370, trials_370=20_000):
    """Random small inputs until the rule picks fewer activities than earliest finish.
    Returns (input, count of failures, smallest failing input)."""
    failures_370, smallest_370 = 0, None
    for _ in range(trials_370):
        n_370 = random.randint(2, 7)
        acts_370 = []
        for _ in range(n_370):
            s_370 = random.randint(0, 15)
            acts_370.append((s_370, s_370 + random.randint(1, 8)))
        if len(rule_370(acts_370)) < len(earliest_finish_370(acts_370)):
            failures_370 += 1
            if smallest_370 is None or len(acts_370) < len(smallest_370):
                smallest_370 = acts_370
    return failures_370, smallest_370


def activity_demo_370(path_370):
    print("=" * 78)
    print(f"Q1.1 Activity selection (earliest finish) from {path_370}")
    print("=" * 78)
    acts_370 = read_activities_370(path_370)
    print("Activities (start, finish):", acts_370)
    chosen_370 = earliest_finish_370(acts_370)
    print(f"Selected {len(chosen_370)}:", chosen_370)
    print(f"Earliest start picks {len(earliest_start_370(acts_370))}, "
          f"shortest duration picks {len(shortest_duration_370(acts_370))}\n")

    print("=" * 78)
    print("Q1.2 Random testing of the other two rules (20,000 inputs each)")
    print("=" * 78)
    random.seed(370)
    for name_370, rule_370 in [("Earliest start", earliest_start_370),
                               ("Shortest duration", shortest_duration_370)]:
        fails_370, example_370 = find_counterexample_370(rule_370)
        print(f"{name_370}: worse than earliest finish on {fails_370:,} of 20,000 inputs")
        print(f"  Smallest bad input found : {sorted(example_370)}")
        print(f"  {name_370:<17} picks    : {rule_370(example_370)}")
        print(f"  Earliest finish picks    : {earliest_finish_370(example_370)}\n")


# ---------------------------------------------------------------
# Q1.3 Fractional knapsack
# ---------------------------------------------------------------
def fractional_knapsack_370(items_370, capacity_370):
    """items = (value, weight). Take items by value/weight, highest first;
    the last item may be taken partly. Returns (total value, list of (item, fraction))."""
    order_370 = sorted(range(len(items_370)),
                       key=lambda i: items_370[i][0] / items_370[i][1], reverse=True)
    total_370, room_370, taken_370 = 0.0, capacity_370, []
    for i_370 in order_370:
        if room_370 <= 0:
            break
        value_370, weight_370 = items_370[i_370]
        fraction_370 = min(1.0, room_370 / weight_370)
        total_370 += fraction_370 * value_370
        room_370 -= fraction_370 * weight_370
        taken_370.append((i_370 + 1, fraction_370))
    return total_370, taken_370


# ---------------------------------------------------------------
# Q1.4 Same greedy rule on 0/1 knapsack vs DP
# ---------------------------------------------------------------
def greedy_01_knapsack_370(items_370, capacity_370):
    """Highest ratio first, but an item is taken whole or skipped."""
    order_370 = sorted(range(len(items_370)),
                       key=lambda i: items_370[i][0] / items_370[i][1], reverse=True)
    total_370, room_370 = 0, capacity_370
    for i_370 in order_370:
        value_370, weight_370 = items_370[i_370]
        if weight_370 <= room_370:
            total_370 += value_370
            room_370 -= weight_370
    return total_370


def dp_01_knapsack_370(items_370, capacity_370):
    """best[w] = most value with weight limit w. Loop w downwards so each item
    is used at most once. O(n * W)."""
    best_370 = [0] * (capacity_370 + 1)
    for value_370, weight_370 in items_370:
        for w_370 in range(capacity_370, weight_370 - 1, -1):
            best_370[w_370] = max(best_370[w_370], best_370[w_370 - weight_370] + value_370)
    return best_370[capacity_370]


def knapsack_demo_370():
    print("=" * 78)
    print("Q1.3 Fractional knapsack (CLRS example, W = 50)")
    print("=" * 78)
    items_370 = [(60, 10), (100, 20), (120, 30)]
    total_370, taken_370 = fractional_knapsack_370(items_370, 50)
    for idx_370, frac_370 in taken_370:
        v_370, w_370 = items_370[idx_370 - 1]
        print(f"  item {idx_370} (value {v_370}, weight {w_370}, ratio {v_370 / w_370:.0f}): "
              f"take {frac_370:.0%}")
    print(f"  Fractional total = {total_370:.0f}")
    print(f"  Same rule on 0/1 = {greedy_01_knapsack_370(items_370, 50)}, "
          f"DP optimum = {dp_01_knapsack_370(items_370, 50)}\n")

    print("=" * 78)
    print("Q1.4 Greedy-by-ratio vs DP on random 0/1 knapsack inputs (10,000 trials)")
    print("=" * 78)
    random.seed(370)
    worst_ratio_370, worst_case_370 = 1.0, None
    below_optimal_370, ratio_sum_370 = 0, 0.0
    trials_370 = 10_000
    for _ in range(trials_370):
        n_370 = random.randint(2, 12)
        items_370 = [(random.randint(1, 60), random.randint(1, 30)) for _ in range(n_370)]
        capacity_370 = random.randint(10, 80)
        greedy_370 = greedy_01_knapsack_370(items_370, capacity_370)
        best_370 = dp_01_knapsack_370(items_370, capacity_370)
        if best_370 == 0:
            continue
        ratio_370 = greedy_370 / best_370
        ratio_sum_370 += ratio_370
        if greedy_370 < best_370:
            below_optimal_370 += 1
        if ratio_370 < worst_ratio_370:
            worst_ratio_370, worst_case_370 = ratio_370, (items_370, capacity_370,
                                                          greedy_370, best_370)
    print(f"Greedy was below the optimum in {below_optimal_370:,} of {trials_370:,} "
          f"inputs ({below_optimal_370 / trials_370:.1%})")
    print(f"Average greedy / optimal = {ratio_sum_370 / trials_370:.4f}")
    print(f"Worst greedy / optimal   = {worst_ratio_370:.4f}")
    items_370, capacity_370, g_370, b_370 = worst_case_370
    print(f"  Worst input: W = {capacity_370}, items (value, weight) = {items_370}")
    print(f"  Greedy = {g_370}, DP optimum = {b_370}\n")

    # a hand-made input showing the ratio can be made as small as we like
    print("Hand-made bad case: items (2, 1) and (W, W), capacity W")
    for capacity_370 in [10, 100, 1000]:
        items_370 = [(2, 1), (capacity_370, capacity_370)]
        g_370 = greedy_01_knapsack_370(items_370, capacity_370)
        b_370 = dp_01_knapsack_370(items_370, capacity_370)
        print(f"  W = {capacity_370:>4}: greedy = {g_370}, optimum = {b_370}, "
              f"ratio = {g_370 / b_370:.4f}")
    print()


if __name__ == "__main__":
    print(f"CSF302 Lab 7 Q1 - Student {STUDENT_ID_370}\n")
    activity_demo_370(sys.argv[1] if len(sys.argv) > 1 else "activities.txt")
    knapsack_demo_370()
