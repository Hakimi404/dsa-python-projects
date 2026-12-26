class Vertex:
    def __init__(self, value):
        self.value = value
        self.edges = {}

    def add_edge(self, vertex, weight):
        self.edges[vertex] = weight

    def get_edge_weight(self, vertex):
        return self.edges[vertex]


class Graph:
    """An undirected, weighted graph."""

    def __init__(self):
        self.graph_dict = {}

    def add_edge(self, a, b, weight):
        for value in (a, b):
            self.graph_dict.setdefault(value, Vertex(value))
        self.graph_dict[a].add_edge(b, weight)
        self.graph_dict[b].add_edge(a, weight)
