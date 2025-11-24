"""
Deterministic Selection Algorithm (Median of Medians)
Worst-case time: O(n)
"""

def median_of_medians(arr, k):
    """
    Returns the k-th smallest element in arr (0-indexed).
    Deterministic algorithm with O(n) worst-case time.
    """

    # Base case: small arrays can be sorted directly
    if len(arr) <= 5:
        return sorted(arr)[k]

    # Step 1: Split into groups of 5
    groups = [arr[i:i+5] for i in range(0, len(arr), 5)]

    # Step 2: Find the median of each group
    medians = [sorted(group)[len(group)//2] for group in groups]

    # Step 3: Recursively find the median of medians
    pivot = median_of_medians(medians, len(medians)//2)

    # Step 4: Partition the array around the pivot
    low = [x for x in arr if x < pivot]
    high = [x for x in arr if x > pivot]
    equal = [x for x in arr if x == pivot]

    # Step 5: Select the correct partition
    if k < len(low):
        return median_of_medians(low, k)
    elif k < len(low) + len(equal):
        return pivot
    else:
        return median_of_medians(high, k - len(low) - len(equal))


# Simple test
if __name__ == "__main__":
    arr = [12, 3, 5, 7, 4, 19, 26]
    k = 3  # 0-indexed → 4th smallest
    result = median_of_medians(arr, k)
    print("Deterministic result:", result)
