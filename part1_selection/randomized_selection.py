"""
Randomized Quickselect Algorithm
Expected time: O(n)
"""

import random

def randomized_select(arr, k):
    """
    Returns the k-th smallest element in arr (0-indexed).
    Expected O(n) time due to random pivot selection.
    """

    if len(arr) == 1:
        return arr[0]

    pivot = random.choice(arr)

    low = [x for x in arr if x < pivot]
    high = [x for x in arr if x > pivot]
    equal = [x for x in arr if x == pivot]

    if k < len(low):
        return randomized_select(low, k)
    elif k < len(low) + len(equal):
        return pivot
    else:
        return randomized_select(high, k - len(low) - len(equal))


# Simple test
if __name__ == "__main__":
    arr = [12, 3, 5, 7, 4, 19, 26]
    k = 3
    result = randomized_select(arr, k)
    print("Randomized result:", result)