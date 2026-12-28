# Data structures and algorithms in Python

[![Tests](https://github.com/Hakimi404/dsa-python-projects/actions/workflows/tests.yml/badge.svg)](https://github.com/Hakimi404/dsa-python-projects/actions/workflows/tests.yml)

You can read about a hash map all day, but it only really makes sense once you have written one. That is the idea of this repo: six little terminal programs, and each one needs a certain data structure or algorithm to work.

The project ideas come from Codecademy's course *Learn Data Structures and Algorithms with Python*. The story, the book list and the other sample data are not from the course.

| Project | What it uses | Start it with |
|---|---|---|
| [Towers of Hanoi](towers_of_hanoi) | Stacks, recursion | `python -m towers_of_hanoi.game` |
| [Blossom](blossom): what does this flower mean? | Hash map with linked lists | `python -m blossom.app iris` |
| [A Sorted Tale](sorted_tale): tidy up a bookshelf | Bubble sort, quicksort, merge sort | `python -m sorted_tale.shop` |
| [Wilderness Escape](wilderness_escape): a story with choices | Trees | `python -m wilderness_escape.story` |
| [SkyRoute](skyroute): get around Vancouver by metro | Graphs, BFS, DFS | `python -m skyroute.app` |
| [Traveling Salesperson](traveling_salesperson): the shortest round trip | Greedy, 2-opt, Held-Karp | `python -m traveling_salesperson.tsp` |

There is nothing to install. Python 3.8 or newer is enough. Run everything from the main folder.

## A few extras

Stuck at Towers of Hanoi? Let the program solve it:

```
python -m towers_of_hanoi.game --solve 3
```

Station closed? SkyRoute finds a way around it, or tells you that there is none:

```
python -m skyroute.app --closed "Stadium-Chinatown" "Olympic Village"
```

Too impatient for the story? `python -m wilderness_escape.story --spoilers` prints every ending.

## Two bugs worth knowing about

**Quicksort crashed on equal books.** With 2,000 books of the same length, the old version put all of them on one side of the pivot, one level deeper for each book, until Python gave up with a `RecursionError`. Now everything equal to the pivot stays in the middle.

**SkyRoute changed its mind.** The neighbours of a station are stored in a set, and a Python set of words has a different order in every run. If two routes were equally short, you got one today and the other tomorrow. Now the neighbours are sorted, and of two equally short routes the one with fewer changes wins.

Both have a test now, so they cannot come back quietly.

## Which one is faster?

- **Sorting:** bubble sort is fine for a shelf that is almost in order, and painful for a long one. `sorted_tale.shop` times all three on 2,000 books.
- **Round trips:** always going to the nearest city is fast, but can go badly wrong. One test has a map where that costs 13 and the best tour only 6. A second step called 2-opt repairs this one, but it does not always find the best tour.
- **The best round trip:** trying every order is hopeless from about 12 cities on. `best_tour_fast` remembers partial tours instead and needs less than a second for 13.

## Tests

```
python -m unittest discover -s tests -t .
```

The metro map is simplified, so please do not plan a real trip with it.
