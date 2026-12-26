import unittest

from traveling_salesperson.graph import Graph
from traveling_salesperson.tsp import best_tour, build_tsp_graph, greedy_tour, improve_tour, tour_cost


class TspTest(unittest.TestCase):
    def test_tours(self):
        graph = build_tsp_graph()
        for city in "abcd":
            tour = greedy_tour(graph, city)
            self.assertEqual((tour[0], tour[-1]), (city, city))
            self.assertEqual(sorted(tour[:-1]), list("abcd"))
            self.assertGreaterEqual(tour_cost(graph, tour), tour_cost(graph, best_tour(graph, city)))

    def test_greedy_is_not_always_best(self):
        graph = Graph()
        for a, b, weight in [("a", "b", 1), ("b", "c", 1), ("c", "d", 1),
                             ("a", "d", 10), ("a", "c", 2), ("b", "d", 2)]:
            graph.add_edge(a, b, weight)
        self.assertEqual(tour_cost(graph, greedy_tour(graph, "a")), 13)
        self.assertEqual(tour_cost(graph, best_tour(graph, "a")), 6)
        self.assertEqual(tour_cost(graph, improve_tour(graph, greedy_tour(graph, "a"))), 6)
