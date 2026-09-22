import random

# Global state: the current sorted array_370
array_370 = []


def generate_array_370():
    """Option 1: Generate n sorted random integers into the global array_370."""
    global array_370
    try:
        n = int(input("Enter n (number of elements): "))
    except ValueError:
        print("Invalid input. Please enter an integer.")
        return
    if n <= 0:
        print("n must be positive.")
        return

    low, high = 0, max(n * 10, 100)
    nums = [random.randint(low, high) for _ in range(n)]
    array_370 = sorted(nums)
    print(f"Generated {n} sorted numbers.")


def display_array_370():
    """Option 2: Display the current array_370."""
    if not array_370:
        print("Array is empty. Generate it first (option 1).")
        return
    print("Array:", array_370)


def binary_search_370(arr, key):
    """
    Standard binary search. Returns (index, comparisons).
    index is -1 if key is not found.
    One 'comparison' = one 3-way check of arr[mid] against key
    (matches the T(n) = T(n/2) + O(1) recurrence, O(1) = 1 comparison/level).
    """
    low, high = 0, len(arr) - 1
    comparisons = 0

    while low <= high:
        comparisons += 1
        mid = (low + high) // 2
        if arr[mid] == key:
            return mid, comparisons
        elif arr[mid] < key:
            low = mid + 1
        else:
            high = mid - 1

    return -1, comparisons


def ternary_search_370(arr, key):
    """
    Standard ternary search. Returns (index, comparisons).
    index is -1 if key is not found.
    Splits the range into 3 parts using two midpoints; up to 3 comparisons
    per level (matches T(n) = T(n/3) + O(1), O(1) = up to 3 comparisons/level).
    """
    low, high = 0, len(arr) - 1
    comparisons = 0

    while low <= high:
        mid1 = low + (high - low) // 3
        mid2 = high - (high - low) // 3

        comparisons += 1
        if arr[mid1] == key:
            return mid1, comparisons

        comparisons += 1
        if arr[mid2] == key:
            return mid2, comparisons

        comparisons += 1
        if key < arr[mid1]:
            high = mid1 - 1
        elif key > arr[mid2]:
            low = mid2 + 1
        else:
            low = mid1 + 1
            high = mid2 - 1

    return -1, comparisons


def search_binary_menu_370():
    """Option 3: Search for a key using Binary Search."""
    if not array_370:
        print("Array is empty. Generate it first (option 1).")
        return
    try:
        key = int(input("Enter key to search for: "))
    except ValueError:
        print("Invalid input. Please enter an integer.")
        return

    index, comparisons = binary_search_370(array_370, key)
    if index != -1:
        print(f"Found {key} at index {index}. Comparisons: {comparisons}")
    else:
        print(f"{key} not found. Comparisons: {comparisons}")


def search_ternary_menu_370():
    """Option 4: Search for a key using Ternary Search."""
    if not array_370:
        print("Array is empty. Generate it first (option 1).")
        return
    try:
        key = int(input("Enter key to search for: "))
    except ValueError:
        print("Invalid input. Please enter an integer.")
        return

    index, comparisons = ternary_search_370(array_370, key)
    if index != -1:
        print(f"Found {key} at index {index}. Comparisons: {comparisons}")
    else:
        print(f"{key} not found. Comparisons: {comparisons}")


def best_case_370():
    """
    Option 5: Best case = key found in minimum possible comparisons.
    For binary search this is the element at the first midpoint examined.
    For ternary search this is the element at the first mid1 examined.
    """
    if not array_370:
        print("Array is empty. Generate it first (option 1).")
        return

    n = len(array_370)
    low, high = 0, n - 1

    mid_b = (low + high) // 2
    key_b = array_370[mid_b]
    idx_b, comp_b = binary_search_370(array_370, key_b)

    mid_t1 = low + (high - low) // 3
    key_t = array_370[mid_t1]
    idx_t, comp_t = ternary_search_370(array_370, key_t)

    print(f"Binary Search best case:  key={key_b} (index {idx_b}), comparisons={comp_b}")
    print(f"Ternary Search best case: key={key_t} (index {idx_t}), comparisons={comp_t}")


def worst_case_370():
    """
    Option 6: Worst case = key absent, and separately the true maximum
    comparisons over every key actually in the array_370 (the "last comparison"
    case, i.e. the element requiring the deepest recursion to confirm).
    """
    if not array_370:
        print("Array is empty. Generate it first (option 1).")
        return

    absent_key = array_370[-1] + 1  # guaranteed not in the sorted array_370
    _, comp_b_absent = binary_search_370(array_370, absent_key)
    _, comp_t_absent = ternary_search_370(array_370, absent_key)

    # scan every present key to find the true worst-case comparison count
    max_b, worst_key_b = comp_b_absent, absent_key
    max_t, worst_key_t = comp_t_absent, absent_key
    for k in array_370:
        _, cb = binary_search_370(array_370, k)
        _, ct = ternary_search_370(array_370, k)
        if cb > max_b:
            max_b, worst_key_b = cb, k
        if ct > max_t:
            max_t, worst_key_t = ct, k

    print(f"Binary Search worst case:  absent key={absent_key} -> comparisons={comp_b_absent}")
    print(f"  Max over all keys: key={worst_key_b}, comparisons={max_b}")
    print(f"Ternary Search worst case: absent key={absent_key} -> comparisons={comp_t_absent}")
    print(f"  Max over all keys: key={worst_key_t}, comparisons={max_t}")


def comparison_table_370():
    """
    Option 7: Step/frequency count comparison table across increasing n.
    Uses a worst-case (absent-key) search on a freshly generated sorted
    array_370 at each size, since that's the case that best exposes the
    difference in recurrence depth: T(n)=T(n/2)+O(1) vs T(n)=T(n/3)+O(1).
    """
    sizes = [10, 50, 100, 500, 1000, 5000, 10000, 50000, 100000]

    print(f"{'n':>8} | {'Binary comps':>13} | {'Ternary comps':>14}")
    print("-" * 42)

    for n in sizes:
        arr = sorted(random.randint(0, n * 10) for _ in range(n))
        absent_key = arr[-1] + 1
        _, comp_b = binary_search_370(arr, absent_key)
        _, comp_t = ternary_search_370(arr, absent_key)
        print(f"{n:>8} | {comp_b:>13} | {comp_t:>14}")


def print_menu_370():
    print("\n" + "=" * 50)
    print("Binary Search vs Ternary Search")
    print("=" * 50)
    print("1. Generate n sorted random numbers -> Array")
    print("2. Display Array")
    print("3. Search for a key using Binary Search")
    print("4. Search for a key using Ternary Search")
    print("5. Step/frequency count for best case")
    print("6. Step/frequency count for worst case")
    print("7. Step/frequency count comparison table across increasing n")
    print("0. Exit")


def main_370():
    while True:
        print_menu_370()
        choice = input("Enter choice: ").strip()

        if choice == "1":
            generate_array_370()
        elif choice == "2":
            display_array_370()
        elif choice == "3":
            search_binary_menu_370()
        elif choice == "4":
            search_ternary_menu_370()
        elif choice == "5":
            best_case_370()
        elif choice == "6":
            worst_case_370()
        elif choice == "7":
            comparison_table_370()
        elif choice == "0":
            print("Exiting.")
            break
        else:
            print("That option isn't implemented yet.")


if __name__ == "__main__":
    main_370()