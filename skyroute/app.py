"""Find the route with the fewest stops between two Vancouver landmarks.

python -m skyroute.app
python -m skyroute.app --closed "Stadium-Chinatown" "Olympic Village"
"""

import argparse
from string import ascii_lowercase

from skyroute.graph_search import bfs, dfs
from skyroute.metro import LANDMARKS, build_graph, trains

CHOICES = dict(zip(ascii_lowercase, LANDMARKS))


def active_stations(graph, closed):
    """Return a copy of the graph without any connection to closed stations."""
    closed = set(closed)
    return {
        station: set() if station in closed else neighbors - closed
        for station, neighbors in graph.items()
    }


def get_route(start_point, end_point, closed=()):
    graph = active_stations(build_graph(), closed)
    routes = []
    for start in LANDMARKS[start_point] - set(closed):
        for end in LANDMARKS[end_point] - set(closed):
            if dfs(graph, start, end):
                routes.append(bfs(graph, start, end))
    # With the same number of stops, take the route with fewer changes. The names settle what is left.
    return min(routes, key=lambda route: (len(route), len(trains(route)), route)) if routes else None


def describe(route):
    stops = len(route) - 1
    if stops == 0:
        return "Both are next to {0}, no ride needed.".format(route[0])
    boarding = trains(route)
    lines = ["{0}  -> {1}".format(station, boarding[station]) if station in boarding else station for station in route]
    return "{0} {1}, {2} {3}:\n  {4}".format(
        stops, "stop" if stops == 1 else "stops", len(boarding) - 1,
        "change" if len(boarding) == 2 else "changes", "\n  ".join(lines))


def ask_landmark(question):
    while True:
        letter = input(question).lower()
        if letter in CHOICES:
            return CHOICES[letter]
        print("Sorry, that's not a landmark we have data on.")


def main():
    parser = argparse.ArgumentParser(description="Routes between Vancouver landmarks")
    parser.add_argument("--closed", nargs="*", default=[], metavar="STATION")
    closed = parser.parse_args().closed
    unknown = set(closed) - set(build_graph())
    if unknown:
        parser.error("unknown station: " + ", ".join(sorted(unknown)))

    for letter, landmark in CHOICES.items():
        print("{0} - {1}".format(letter, landmark))
    while True:
        start = ask_landmark("Where are you coming from? ")
        end = ask_landmark("Where are you headed? ")
        route = get_route(start, end, closed)
        if route:
            print("\n{0} to {1}: {2}\n".format(start, end, describe(route)))
        else:
            print("\nThere is currently no route between {0} and {1}.\n".format(start, end))
        if input("Another route? y/n ").lower() != "y":
            break


if __name__ == "__main__":
    main()
