import unittest

from blossom.app import build_map
from blossom.flowers import FLOWERS
from blossom.hash_map import HashMap


class BlossomTest(unittest.TestCase):
    def test_all_flowers_found(self):
        blossom = build_map()
        for name, meaning in FLOWERS:
            self.assertEqual(blossom.retrieve(name), meaning)
        self.assertIsNone(blossom.retrieve("cactus"))

    def test_collision_and_overwrite(self):
        table = HashMap(1)
        table.assign("ab", 1)
        table.assign("ba", 2)
        table.assign("ab", 3)
        self.assertEqual((table.retrieve("ab"), table.retrieve("ba")), (3, 2))
