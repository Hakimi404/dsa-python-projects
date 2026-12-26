"""Sorting algorithms that take the order as a function.

comparison_function(a, b) returns True if a belongs after b.
"""

import random


def bubble_sort(arr, comparison_function):
    """Sort in place and return the number of swaps."""
    swaps = 0
    is_sorted = False
    while not is_sorted:
        is_sorted = True
        for idx in range(len(arr) - 1):
            if comparison_function(arr[idx], arr[idx + 1]):
                arr[idx], arr[idx + 1] = arr[idx + 1], arr[idx]
                swaps += 1
                is_sorted = False
    return swaps


def quicksort(arr, start, end, comparison_function):
    """Sort arr[start..end] in place with a random pivot."""
    if start >= end:
        return
    pivot_idx = random.randrange(start, end + 1)
    pivot = arr[pivot_idx]
    arr[end], arr[pivot_idx] = arr[pivot_idx], arr[end]
    less_than_pointer = start
    for i in range(start, end):
        if comparison_function(pivot, arr[i]):
            arr[i], arr[less_than_pointer] = arr[less_than_pointer], arr[i]
            less_than_pointer += 1
    arr[end], arr[less_than_pointer] = arr[less_than_pointer], arr[end]
    quicksort(arr, start, less_than_pointer - 1, comparison_function)
    quicksort(arr, less_than_pointer + 1, end, comparison_function)
