import random
import time
import csv

# 1. Linear Search
def Linear_Search_370(data_list, target_value):

    #Scans the list from left to right, one element at a time, until the target is found or the list ends.
    #Returns the index of target_value, or -1 if not found.
  
    for index in range(len(data_list)):
        if data_list[index] == target_value:
            return index
    return -1

# 2. Binary Search (list MUST already be sorted)
def Binary_Search_370(sorted_list, target_value):
    
    #Repeatedly halves the search interval of a SORTED list.
    #Returns the index of target_value, or -1 if not found.
   
    low_index = 0
    high_index = len(sorted_list) - 1

    while low_index <= high_index:
        mid_index = (low_index + high_index) // 2
        mid_value = sorted_list[mid_index]

        if mid_value == target_value:
            return mid_index
        elif mid_value < target_value:
            low_index = mid_index + 1
        else:
            high_index = mid_index - 1

    return -1

# 3. Generate a random dataset of a given size
def Generate_Random_Dataset_370(size, max_value=None):
    
    #Creates a list of 'size' random integers.
    #Values are drawn from a wide range so that duplicates are rare.
  
    if max_value is None:
        max_value = size * 10
    dataset = [random.randint(0, max_value) for _ in range(size)]
    return dataset

# 4 & 5. Measure average execution time of both algorithms
def Measure_Search_Algorithms_370(input_sizes, trials_per_size=5):

    #For every size in input_sizes:
      #- build a random dataset (unsorted, used for Linear Search)
      #- build a sorted copy (used for Binary Search)
      #- run each algorithm 'trials_per_size' times, each time searching for a randomly chosen target
      #- record the AVERAGE execution time in seconds
    #Returns a list of dictionaries (one row of results per size).
  
    results = []

    for size in input_sizes:
        unsorted_data = Generate_Random_Dataset_370(size)
        sorted_data = sorted(unsorted_data)

        linear_time_total = 0.0
        binary_time_total = 0.0

        for _ in range(trials_per_size):
            # Pick a target that exists in the list half the time,
            # and a random (possibly missing) value the other half,
            # so timings reflect a realistic average case.
            if random.random() < 0.5:
                target = random.choice(unsorted_data)
            else:
                target = random.randint(0, size * 10)

            #Linear Search timing (on the unsorted data) 
            start_time = time.perf_counter()
            Linear_Search_370(unsorted_data, target)
            end_time = time.perf_counter()
            linear_time_total += (end_time - start_time)

            #Binary Search timing 
            # Sorting itself is a pre-processing step (step 4),
            # not counted as part of the Binary Search time.
            start_time = time.perf_counter()
            Binary_Search_370(sorted_data, target)
            end_time = time.perf_counter()
            binary_time_total += (end_time - start_time)

        avg_linear_time = linear_time_total / trials_per_size
        avg_binary_time = binary_time_total / trials_per_size

        results.append({
            "size": size,
            "avg_linear_search_sec": avg_linear_time,
            "avg_binary_search_sec": avg_binary_time,
        })

        print(f"Size = {size:>9,} | "
              f"Linear Search avg = {avg_linear_time:.8f} s | "
              f"Binary Search avg = {avg_binary_time:.8f} s")

    return results


def Save_Results_To_CSV_370(results, filename):
    with open(filename, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["size", "avg_linear_search_sec", "avg_binary_search_sec"])
        writer.writeheader()
        writer.writerows(results)


if __name__ == "__main__":
    INPUT_SIZES_370 = [1_000, 5_000, 10_000, 50_000, 100_000, 500_000, 1_000_000]

    print("=" * 80)
    print("QUESTION 1: Linear Search vs Binary Search")
    print("=" * 80)

    search_results_370 = Measure_Search_Algorithms_370(INPUT_SIZES_370, trials_per_size=5)
    Save_Results_To_CSV_370(search_results_370, "q1_search_results_370.csv")
    print("\nResults saved to q1_search_results_370.csv")