import unittest

from sorted_tale.shop import (by_author_ascending, by_title_ascending, by_total_length,
                              load_books, make_books, total_length)
from sorted_tale.sorts import bubble_sort, merge_sort, quicksort


class SortedTaleTest(unittest.TestCase):
    def test_small_shelf(self):
        for compare, key in [(by_title_ascending, "title_lower"), (by_author_ascending, "author_lower")]:
            first, second = load_books(), load_books()
            expected = sorted(book[key] for book in first)
            bubble_sort(first, compare)
            quicksort(second, 0, len(second) - 1, compare)
            self.assertEqual([book[key] for book in first], expected)
            self.assertEqual([book[key] for book in second], expected)

    def test_long_shelf(self):
        books = make_books(2000)
        quicksort(books, 0, len(books) - 1, by_total_length)
        lengths = [total_length(book) for book in books]
        self.assertEqual(lengths, sorted(lengths))

    def test_quicksort_with_many_equal_books(self):
        same = [7] * 5000
        quicksort(same, 0, len(same) - 1, lambda a, b: a > b)
        few_values = [i % 3 for i in range(5000)]
        quicksort(few_values, 0, len(few_values) - 1, lambda a, b: a > b)
        self.assertEqual(few_values, sorted(few_values))

    def test_empty(self):
        self.assertEqual(bubble_sort([], by_title_ascending), 0)
        quicksort([], 0, -1, by_title_ascending)

    def test_merge_sort_is_stable(self):
        books = make_books(500)
        self.assertEqual(merge_sort(books, by_total_length), sorted(books, key=total_length))
        self.assertEqual(merge_sort([], by_total_length), [])

    def test_bubble_sort_skips_the_sorted_end(self):
        calls = []

        def after(a, b):
            calls.append((a, b))
            return a > b

        numbers = [2, 1] + list(range(3, 101))
        self.assertEqual(bubble_sort(numbers, after), 1)
        self.assertEqual(numbers, list(range(1, 101)))
        self.assertEqual(len(calls), 99)  # one round is enough
