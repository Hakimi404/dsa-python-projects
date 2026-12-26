import unittest

from skyroute.app import describe, get_route


class SkyRouteTest(unittest.TestCase):
    def test_shortest_route(self):
        self.assertEqual(get_route("Canada Place", "Science World"),
                         ["Burrard", "Granville", "Stadium-Chinatown", "Main Street-Science World"])

    def test_same_station(self):
        self.assertEqual(len(get_route("Canada Place", "Stanley Park")), 1)

    def test_closed_stations(self):
        closed = ["Stadium-Chinatown", "Olympic Village"]
        self.assertIsNone(get_route("Canada Place", "Science World", closed))
        self.assertIsNone(get_route("Canada Place", "Kitsilano Beach", closed))
        self.assertIsNotNone(get_route("Canada Place", "Robson Square", closed))

    def test_describe(self):
        self.assertIn("no ride needed", describe(["Burrard"]))
        self.assertTrue(describe(["Burrard", "Granville"]).startswith("1 stop:"))
        self.assertTrue(describe(["Waterfront", "Burrard", "Granville"]).startswith("2 stops:"))
