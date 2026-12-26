"""Nearest neighbour (greedy) tour compared with the best tour.

Both functions expect a complete graph: every city is linked to every other one.
"""

from itertools import permutations

from traveling_salesperson.graph import Graph


def build_tsp_graph():
    graph = Graph()
    for a, b, weight in [("a", "b", 3), ("a", "c", 4), ("a", "d", 5),
                         ("b", "c", 2), ("b", "d", 6), ("c", "d", 1)]:
        graph.add_edge(a, b, weight)
    return graph


def tour_cost(graph, tour):
    return sum(graph.graph_dict[a].get_edge_weight(b) for a, b in zip(tour, tour[1:]))


def greedy_tour(graph, start):
    """Always go to the nearest unvisited city, then return to the start."""
    tour = [start]
    unvisited = set(graph.graph_dict) - {start}
    while unvisited:
        edges = graph.graph_dict[tour[-1]].edges
        nearest = min(unvisited, key=lambda city: (edges[city], city))
        tour.append(nearest)
        unvisited.remove(nearest)
    return tour + [start]


def improve_tour(graph, tour):
    """Reverse parts of the tour as long as that makes it shorter (2-opt)."""
    improved = True
    while improved:
        improved = False
        for i in range(1, len(tour) - 2):
            for j in range(i + 1, len(tour) - 1):
                candidate = tour[:i] + tour[i:j + 1][::-1] + tour[j + 1:]
                if tour_cost(graph, candidate) < tour_cost(graph, tour):
                    tour = candidate
                    improved = True
    return tour


def best_tour(graph, start):
    """Try every order. Exact, but only usable for a few cities."""
    others = sorted(set(graph.graph_dict) - {start})
    tours = ([start, *order, start] for order in permutations(others))
    return min(tours, key=lambda tour: tour_cost(graph, tour))


if __name__ == "__main__":
    graph = build_tsp_graph()
    for city in graph.graph_dict:
        greedy, best = greedy_tour(graph, city), best_tour(graph, city)
        print("From {0}: greedy {1} costs {2}, best {3} costs {4}".format(
            city, "-".join(greedy), tour_cost(graph, greedy),
            "-".join(best), tour_cost(graph, best)))
