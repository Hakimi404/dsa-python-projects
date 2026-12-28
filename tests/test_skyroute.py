import os
import subprocess
import sys
import unittest

from skyroute.app import describe, get_route
from skyroute.metro import LINES, NAMES, trains


class SkyRouteTest(unittest.TestCase):
    def test_shortest_route(self):
        self.assertEqual(get_route("Canada Place", "Science World"),
                         ["Burrard", "Granville", "Stadium-Chinatown", "Main Street-Science World"])

    def test_same_station(self):
        self.assertEqual(len(get_route("Canada Place", "Stanley Park")), 1)

    def test_same_question_same_route(self):
        code = ("from skyroute.app import get_route; from skyroute.metro import LANDMARKS; "
                "print([get_route(a, b) for a in LANDMARKS for b in LANDMARKS])")
        answers = {subprocess.run([sys.executable, "-c", code], stdout=subprocess.PIPE, check=True,
                                  env={**os.environ, "PYTHONHASHSEED": str(seed)}).stdout for seed in range(1, 6)}
        self.assertEqual(len(answers), 1)

    def test_closed_stations(self):
        closed = ["Stadium-Chinatown", "Olympic Village"]
        self.assertIsNone(get_route("Canada Place", "Science World", closed))
        self.assertIsNone(get_route("Canada Place", "Kitsilano Beach", closed))
        self.assertIsNotNone(get_route("Canada Place", "Robson Square", closed))

    def test_describe(self):
        self.assertIn("no ride needed", describe(["Burrard"]))
        self.assertTrue(describe(["Burrard", "Granville"]).startswith("1 stop, 0 changes:"))
        self.assertTrue(describe(["Waterfront", "Burrard", "Granville"]).startswith("2 stops, 0 changes:"))

    def test_where_to_change_trains(self):
        self.assertEqual(trains(["Burrard", "Waterfront", "Vancouver City Centre"]),
                         {"Burrard": "Expo Line", "Waterfront": "Canada Line"})
        self.assertEqual(trains(["Lougheed Town Centre", "Production Way-University", "Lake City Way"]),
                         {"Lougheed Town Centre": "Millennium Line"})
        self.assertIn("Waterfront  -> Canada Line", describe(["Burrard", "Waterfront", "Vancouver City Centre"]))
        self.assertEqual(len(LINES), len(NAMES))
