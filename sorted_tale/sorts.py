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
    """Sort arr[start..end] in place with a random pivot.

    Items equal to the pivot stay in the middle and are never touched again. Without that,
    a long shelf of equally long titles went one level deeper per book and crashed.
    """
    if start >= end:
        return
    pivot = arr[random.randrange(start, end + 1)]
    smaller, i, larger = start, start, end
    while i <= larger:
        if comparison_function(pivot, arr[i]):
            arr[i], arr[smaller] = arr[smaller], arr[i]
            smaller += 1
            i += 1
        elif comparison_function(arr[i], pivot):
            arr[i], arr[larger] = arr[larger], arr[i]
            larger -= 1
        else:
            i += 1
    quicksort(arr, start, smaller - 1, comparison_function)
    quicksort(arr, larger + 1, end, comparison_function)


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
