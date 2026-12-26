"""Sorting algorithms that take the order as a function.

comparison_function(a, b) returns True if a belongs after b.
"""

import random


def bubble_sort(arr, comparison_function):
    """Sort in place and return the number of swaps."""
    swaps = 0
    end = len(arr) - 1
    while end > 0:
        last_swap = 0
        for idx in range(end):
            if comparison_function(arr[idx], arr[idx + 1]):
                arr[idx], arr[idx + 1] = arr[idx + 1], arr[idx]
                swaps += 1
                last_swap = idx
        end = last_swap  # everything behind the last swap is already in order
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


def merge_sort(arr, comparison_function):
    """Return a new sorted list. Equal items keep their order."""
    if len(arr) <= 1:
        return arr[:]
    middle = len(arr) // 2
    left = merge_sort(arr[:middle], comparison_function)
    right = merge_sort(arr[middle:], comparison_function)
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if comparison_function(left[i], right[j]):
            result.append(right[j])
            j += 1
        else:
            result.append(left[i])
            i += 1
    return result + left[i:] + right[j:]
