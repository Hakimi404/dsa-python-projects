# Data structures and algorithms in Python

Six small terminal programs, each built around one data structure or algorithm. They are based on the project ideas in Codecademy's course *Learn Data Structures and Algorithms with Python*. The story, book list and other sample data here are not the course's files.

| Project | Topic | Run it |
|---|---|---|
| [Towers of Hanoi](towers_of_hanoi) | Stacks | `python -m towers_of_hanoi.game` |
| [Blossom](blossom), the meaning of flowers | Hash map with linked lists | `python -m blossom.app iris` |
| [A Sorted Tale](sorted_tale), sorting a bookshelf | Bubble sort, quicksort and merge sort | `python -m sorted_tale.shop` |
| [Wilderness Escape](wilderness_escape), a story with choices | Trees | `python -m wilderness_escape.story` |
| [SkyRoute](skyroute), routes in the Vancouver metro | Graphs, BFS and DFS | `python -m skyroute.app` |
| [Traveling Salesperson](traveling_salesperson) | Greedy algorithm and brute force | `python -m traveling_salesperson.tsp` |

Towers of Hanoi can print the shortest solution:

```
python -m towers_of_hanoi.game --solve 3
```

SkyRoute shows where to change trains. It can also handle closed stations:

```
python -m skyroute.app --closed "Stadium-Chinatown" "Olympic Village"
```

## Setup

You need Python 3.8 or newer. There is nothing to install. Run all commands from the main folder.

## Tests

```
python -m unittest discover -s tests -t .
```

## Good to know

- Bubble sort needs few swaps when a list is almost sorted, but is much slower than quicksort on a long list. `sorted_tale.shop` times all three sorts on 2,000 books.
- The greedy tour is fast but not always the shortest. One of the tests shows a graph where it costs 13 and the best tour costs 6. The 2-opt step (`improve_tour`) repairs that one.
- The metro map is simplified and may not match the current network.
