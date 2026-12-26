"""Sort a bookshelf in different orders and compare two algorithms."""

import csv
import random
import time
from pathlib import Path

from sorted_tale.sorts import bubble_sort, quicksort


def load_books(path=Path(__file__).with_name("books.csv")):
    with open(path, encoding="utf-8") as file:
        books = list(csv.DictReader(file))
    for book in books:
        book["title_lower"] = book["title"].lower()
        book["author_lower"] = book["author"].lower()
    return books


def make_books(count, seed=1):
    """Make a long random shelf, so that the speed difference shows."""
    rng = random.Random(seed)

    def word():
        return "".join(rng.choices("abcdefghijklmnopqrstuvwxyz", k=rng.randint(3, 12)))

    return [{"title": word(), "author": word()} for _ in range(count)]


def by_title_ascending(book_a, book_b):
    return book_a["title_lower"] > book_b["title_lower"]


def by_author_ascending(book_a, book_b):
    return book_a["author_lower"] > book_b["author_lower"]


def total_length(book):
    return len(book["title"]) + len(book["author"])


def by_total_length(book_a, book_b):
    return total_length(book_a) > total_length(book_b)


def main():
    shelf = load_books()

    by_title = shelf.copy()
    print("By title: {0} swaps with bubble sort".format(bubble_sort(by_title, by_title_ascending)))
    for book in by_title:
        print("  " + book["title"])

    by_author = shelf.copy()
    print("By author: {0} swaps with bubble sort".format(bubble_sort(by_author, by_author_ascending)))
    for book in by_author:
        print("  " + book["author"])

    long_shelf = make_books(2000)
    copy = long_shelf.copy()
    start = time.perf_counter()
    bubble_sort(copy, by_total_length)
    middle = time.perf_counter()
    quicksort(long_shelf, 0, len(long_shelf) - 1, by_total_length)
    end = time.perf_counter()
    print("2000 books: bubble sort {0:.3f} s, quicksort {1:.3f} s".format(middle - start, end - middle))


if __name__ == "__main__":
    main()
