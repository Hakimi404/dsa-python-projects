import random
import unittest
from itertools import combinations

from traveling_salesperson.graph import Graph, Vertex
from traveling_salesperson.tsp import (best_tour, best_tour_fast, build_tsp_graph, greedy_tour,
                                       improve_tour, tour_cost)


def random_graph(size, rng):
    graph = Graph()
    for a, b in combinations(range(size), 2):
        graph.add_edge(a, b, rng.randint(1, 50))
    return graph


def single_city():
    graph = Graph()
    graph.graph_dict[0] = Vertex(0)
    return graph


class TspTest(unittest.TestCase):
    def test_tours(self):
        graph = build_tsp_graph()
        for city in "abcd":
            tour = greedy_tour(graph, city)
            self.assertEqual((tour[0], tour[-1]), (city, city))
            self.assertEqual(sorted(tour[:-1]), list("abcd"))
            self.assertGreaterEqual(tour_cost(graph, tour), tour_cost(graph, best_tour(graph, city)))

    def test_fast_search_finds_the_same_cost(self):
        rng = random.Random(1)
        for size in range(1, 8):
            graph = random_graph(size, rng) if size > 1 else single_city()
            fast = best_tour_fast(graph, 0)
            self.assertEqual((fast[0], fast[-1], sorted(fast[:-1])), (0, 0, list(range(size))))
            if size > 1:
                self.assertEqual(tour_cost(graph, fast), tour_cost(graph, best_tour(graph, 0)))

    def test_greedy_is_not_always_best(self):
        graph = Graph()
        for a, b, weight in [("a", "b", 1), ("b", "c", 1), ("c", "d", 1),
                             ("a", "d", 10), ("a", "c", 2), ("b", "d", 2)]:
            graph.add_edge(a, b, weight)
        self.assertEqual(tour_cost(graph, greedy_tour(graph, "a")), 13)
        self.assertEqual(tour_cost(graph, best_tour(graph, "a")), 6)
        self.assertEqual(tour_cost(graph, improve_tour(graph, greedy_tour(graph, "a"))), 6)
