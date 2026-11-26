"""
CSF302 Assignment 3 - Part A
Student: Wangchuk Gyeltshen (02240370)
Sorting daily mobile-payment amounts for a bank in Thimphu.

Both functions sort a list of integers IN PLACE into ascending order
and return None (like list.sort()).
"""

import random


# ---------------------------------------------------------------------------
# Basic quicksort: Lomuto partition, last element as pivot
# ---------------------------------------------------------------------------
def quicksort_basic(a_370):
    """Textbook quicksort. Fast on random data, but Theta(n^2) time and
    O(n) recursion depth on sorted data or data with many duplicates."""
    _quicksort_basic(a_370, 0, len(a_370) - 1)


def _quicksort_basic(a_370, lo_370, hi_370):
    if lo_370 < hi_370:
        p_370 = _lomuto_partition(a_370, lo_370, hi_370)
        _quicksort_basic(a_370, lo_370, p_370 - 1)
        _quicksort_basic(a_370, p_370 + 1, hi_370)


def _lomuto_partition(a_370, lo_370, hi_370):
    """Lomuto partition around pivot a[hi]. Returns the pivot's final index.
    After it: a[lo..p-1] <= pivot, a[p] = pivot, a[p+1..hi] > pivot."""
    pivot_370 = a_370[hi_370]
    i_370 = lo_370 - 1
    for j_370 in range(lo_370, hi_370):
        if a_370[j_370] <= pivot_370:
            i_370 += 1
            a_370[i_370], a_370[j_370] = a_370[j_370], a_370[i_370]
    a_370[i_370 + 1], a_370[hi_370] = a_370[hi_370], a_370[i_370 + 1]
    return i_370 + 1


# ---------------------------------------------------------------------------
# Improved quicksort
# ---------------------------------------------------------------------------
def quicksort_improved(a_370, cutoff=16):
    """Quicksort with
       1. a random pivot, so sorted input is no longer a worst case;
       2. three-way partition (< pivot, = pivot, > pivot), so runs of equal
          amounts (Nu 100, Nu 500) are finished in one pass;
       3. insertion sort for parts of size <= cutoff;
       4. recursion on the smaller part and a loop on the larger part, so
          the recursion depth is at most about log2(n).
    """
    if cutoff < 1:
        raise ValueError("cutoff must be at least 1")
    _quicksort_improved(a_370, 0, len(a_370) - 1, cutoff)


def _quicksort_improved(a_370, lo_370, hi_370, cutoff_370):
    while hi_370 - lo_370 + 1 > cutoff_370:
        lt_370, gt_370 = _three_way_partition(a_370, lo_370, hi_370)
        # a[lo..lt-1] < pivot, a[lt..gt] == pivot, a[gt+1..hi] > pivot
        if lt_370 - lo_370 < hi_370 - gt_370:
            _quicksort_improved(a_370, lo_370, lt_370 - 1, cutoff_370)  # smaller part
            lo_370 = gt_370 + 1                                          # loop on larger
        else:
            _quicksort_improved(a_370, gt_370 + 1, hi_370, cutoff_370)  # smaller part
            hi_370 = lt_370 - 1                                          # loop on larger
    _insertion_sort(a_370, lo_370, hi_370)


def _three_way_partition(a_370, lo_370, hi_370):
    """Dutch national flag partition around a random pivot.
    Returns (lt, gt) with a[lt..gt] all equal to the pivot."""
    pivot_370 = a_370[random.randint(lo_370, hi_370)]
    lt_370, i_370, gt_370 = lo_370, lo_370, hi_370
    while i_370 <= gt_370:
        if a_370[i_370] < pivot_370:
            a_370[lt_370], a_370[i_370] = a_370[i_370], a_370[lt_370]
            lt_370 += 1
            i_370 += 1
        elif a_370[i_370] > pivot_370:
            a_370[i_370], a_370[gt_370] = a_370[gt_370], a_370[i_370]
            gt_370 -= 1
        else:
            i_370 += 1
    return lt_370, gt_370


def _insertion_sort(a_370, lo_370, hi_370):
    """Sort a[lo..hi] in place by insertion sort."""
    for i_370 in range(lo_370 + 1, hi_370 + 1):
        key_370 = a_370[i_370]
        j_370 = i_370 - 1
        while j_370 >= lo_370 and a_370[j_370] > key_370:
            a_370[j_370 + 1] = a_370[j_370]
            j_370 -= 1
        a_370[j_370 + 1] = key_370


if __name__ == "__main__":
    data_370 = [500, 100, 100, 250, 500, 100, 1000, 50]
    copy_370 = data_370[:]
    quicksort_basic(data_370)
    quicksort_improved(copy_370)
    print("basic   :", data_370)
    print("improved:", copy_370)
