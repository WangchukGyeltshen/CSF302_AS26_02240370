import random
import time
import csv

# 1. Bubble Sort
def Bubble_Sort_370(input_array):
  
    #Repeatedly steps through the array, compares adjacent elements, and swaps them if they are in the wrong order.
    #An early-exit flag stops the algorithm once no swaps are made (best case becomes O(n) for an already sorted array).
    #Sorts a COPY of the array and returns it (does not modify caller's list).
    
    array_copy = input_array.copy()
    n = len(array_copy)

    for pass_number in range(n - 1):
        swapped_this_pass = False

        for j in range(0, n - pass_number - 1):
            if array_copy[j] > array_copy[j + 1]:
                array_copy[j], array_copy[j + 1] = array_copy[j + 1], array_copy[j]
                swapped_this_pass = True

        if not swapped_this_pass:
            break

    return array_copy

# 2. Merge Sort
def Merge_Two_Sorted_Halves_370(left_half, right_half):
  
    # Helper function: merges two already-sorted lists into one sorted list.
    
    merged_result = []
    i = 0
    j = 0

    while i < len(left_half) and j < len(right_half):
        if left_half[i] <= right_half[j]:
            merged_result.append(left_half[i])
            i += 1
        else:
            merged_result.append(right_half[j])
            j += 1

    # Append any remaining elements (one of these loops does nothing)
    while i < len(left_half):
        merged_result.append(left_half[i])
        i += 1

    while j < len(right_half):
        merged_result.append(right_half[j])
        j += 1

    return merged_result


def Merge_Sort_370(input_array):
    #Classic divide-and-conquer sort:
    #- Splits the array into two halves.
    #- Recursively sorts each half.
    #- Merges the two sorted halves together.
    #Returns a NEW sorted list.
    
    if len(input_array) <= 1:
        return input_array.copy()

    middle_index = len(input_array) // 2
    left_part = input_array[:middle_index]
    right_part = input_array[middle_index:]

    sorted_left = Merge_Sort_370(left_part)
    sorted_right = Merge_Sort_370(right_part)

    return Merge_Two_Sorted_Halves_370(sorted_left, sorted_right)

# 3. Generate a random array
def Generate_Random_Array_370(size, max_value=None):
    if max_value is None:
        max_value = size * 10
    return [random.randint(0, max_value) for _ in range(size)]

# 4. Measure average execution time
def Measure_Sorting_Algorithms_370(input_sizes, trials_by_size):

    #trials_by_size: dict mapping size -> number of trials to run fewer trials for larger sizes keeps total run time reasonable, since Bubble Sort is O(n^2)).
    
    results = []

    for size in input_sizes:
        trials = trials_by_size.get(size, 3)

        bubble_time_total = 0.0
        merge_time_total = 0.0

        for _ in range(trials):
            base_array = Generate_Random_Array_370(size)

            start_time = time.perf_counter()
            Bubble_Sort_370(base_array)
            end_time = time.perf_counter()
            bubble_time_total += (end_time - start_time)

            start_time = time.perf_counter()
            Merge_Sort_370(base_array)
            end_time = time.perf_counter()
            merge_time_total += (end_time - start_time)

        avg_bubble_time = bubble_time_total / trials
        avg_merge_time = merge_time_total / trials

        results.append({
            "size": size,
            "avg_bubble_sort_sec": avg_bubble_time,
            "avg_merge_sort_sec": avg_merge_time,
        })

        print(f"Size = {size:>6,} (trials={trials}) | "
              f"Bubble Sort avg = {avg_bubble_time:.6f} s | "
              f"Merge Sort avg = {avg_merge_time:.6f} s")

    return results


def Save_Results_To_CSV_370(results, filename):
    with open(filename, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["size", "avg_bubble_sort_sec", "avg_merge_sort_sec"])
        writer.writeheader()
        writer.writerows(results)


if __name__ == "__main__":
    INPUT_SIZES_370 = [100, 500, 1000, 2000, 4000, 8000]

    # Fewer trials for the largest sizes because Bubble Sort is O(n^2)
    TRIALS_BY_SIZE_370 = {
        100: 10,
        500: 10,
        1000: 5,
        2000: 5,
        4000: 3,
        8000: 3,
    }

    print("=" * 80)
    print("QUESTION 2: Bubble Sort vs Merge Sort")
    print("=" * 80)

    sorting_results_370 = Measure_Sorting_Algorithms_370(INPUT_SIZES_370, TRIALS_BY_SIZE_370)
    Save_Results_To_CSV_370(sorting_results_370, "q2_sorting_results_370.csv")
    print("\nResults saved to q2_sorting_results_370.csv")