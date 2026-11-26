"""
CSF302 Assignment 2 - Part A
Student: Wangchuk Gyeltshen (02240370)
Closest pair of camera traps (points) in Jigme Dorji National Park.

Both functions take a list of n >= 2 points (x, y) and return (d, i, j):
    d     : the smallest Euclidean distance between any two points
    i < j : the indices of those two points in the ORIGINAL list
"""

import math


def _dist(p_370, q_370):
    """Euclidean distance between points p_370 and q_370."""
    return math.hypot(p_370[0] - q_370[0], p_370[1] - q_370[1])


def _check_input(points_370):
    if len(points_370) < 2:
        raise ValueError("need at least 2 points")


# ---------------------------------------------------------------------------
# Brute force: Theta(n^2)
# ---------------------------------------------------------------------------
def closest_pair_brute(points_370):
    """Compare every pair of points. Theta(n^2) comparisons."""
    _check_input(points_370)
    n_370 = len(points_370)
    best_370 = (math.inf, -1, -1)
    for i_370 in range(n_370):
        for j_370 in range(i_370 + 1, n_370):
            d_370 = _dist(points_370[i_370], points_370[j_370])
            if d_370 < best_370[0]:
                best_370 = (d_370, i_370, j_370)
    return best_370


# ---------------------------------------------------------------------------
# Divide and conquer: Theta(n log n)
# ---------------------------------------------------------------------------
def closest_pair(points_370):
    """Divide and conquer closest pair.

    1. Sort the point indices by x once.
    2. Split at the middle, solve the left and right halves recursively.
    3. Let delta be the better of the two answers. Check the strip of
       width 2*delta around the dividing line, with the strip points in
       y order, comparing each point only with the next points whose y
       is less than delta above it (at most 7 of them).
    Each call also returns its points sorted by y (merged like merge sort),
    so the strip never needs to be re-sorted and the work per level is O(n).
    """
    _check_input(points_370)
    n_370 = len(points_370)
    # work with indices so we can report the original positions i, j
    px_370 = sorted(range(n_370), key=lambda k: (points_370[k][0], points_370[k][1]))
    (d_370, i_370, j_370), _ = _closest_rec(points_370, px_370)
    return (d_370, min(i_370, j_370), max(i_370, j_370))


def _closest_rec(points_370, px_370):
    """px_370: indices sorted by x. Returns ((d, i, j), indices sorted by y)."""
    n_370 = len(px_370)

    # Base case: 2 or 3 points, just check every pair.
    if n_370 <= 3:
        best_370 = (math.inf, -1, -1)
        for a_370 in range(n_370):
            for b_370 in range(a_370 + 1, n_370):
                d_370 = _dist(points_370[px_370[a_370]], points_370[px_370[b_370]])
                if d_370 < best_370[0]:
                    best_370 = (d_370, px_370[a_370], px_370[b_370])
        py_370 = sorted(px_370, key=lambda k: points_370[k][1])
        return best_370, py_370

    # Divide at the middle index (not the middle x value), so the
    # recursion still splits evenly when many points share the same x.
    mid_370 = n_370 // 2
    mid_x_370 = points_370[px_370[mid_370]][0]

    # Conquer: solve both halves.
    best_left_370, ly_370 = _closest_rec(points_370, px_370[:mid_370])
    best_right_370, ry_370 = _closest_rec(points_370, px_370[mid_370:])
    best_370 = best_left_370 if best_left_370[0] <= best_right_370[0] else best_right_370

    # Merge the two y-sorted lists: O(n).
    py_370 = []
    a_370 = b_370 = 0
    while a_370 < len(ly_370) and b_370 < len(ry_370):
        if points_370[ly_370[a_370]][1] <= points_370[ry_370[b_370]][1]:
            py_370.append(ly_370[a_370])
            a_370 += 1
        else:
            py_370.append(ry_370[b_370])
            b_370 += 1
    py_370.extend(ly_370[a_370:])
    py_370.extend(ry_370[b_370:])

    # Combine: check the strip of width 2*delta around the dividing line.
    delta_370 = best_370[0]
    strip_370 = [k for k in py_370 if abs(points_370[k][0] - mid_x_370) < delta_370]
    for a_370 in range(len(strip_370)):
        for b_370 in range(a_370 + 1, len(strip_370)):
            if points_370[strip_370[b_370]][1] - points_370[strip_370[a_370]][1] >= delta_370:
                break  # every later point is even further away in y
            d_370 = _dist(points_370[strip_370[a_370]], points_370[strip_370[b_370]])
            if d_370 < delta_370:
                delta_370 = d_370
                best_370 = (d_370, strip_370[a_370], strip_370[b_370])

    return best_370, py_370


if __name__ == "__main__":
    pts_370 = [(2, 3), (12, 30), (40, 50), (5, 1), (12, 10), (3, 4)]
    print("brute :", closest_pair_brute(pts_370))
    print("d & c :", closest_pair(pts_370))
