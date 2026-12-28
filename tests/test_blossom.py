import unittest

from blossom.app import build_map, look_up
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

    def test_grows_and_keeps_all_items(self):
        table = HashMap(2)
        for number in range(100):
            table.assign(str(number), number)
        table.assign("5", 5)
        self.assertEqual(len(table), 100)
        self.assertGreaterEqual(table.array_size, 100)
        self.assertEqual([table.retrieve(str(n)) for n in range(100)], list(range(100)))

    def test_remove(self):
        table = HashMap(1)
        for key in "abc":
            table._chain(key).insert([key, key.upper()])  # all three in one chain
            table.count += 1
        self.assertTrue(table.remove("b"))  # in the middle
        self.assertEqual([table.retrieve(key) for key in "abc"], ["A", None, "C"])
        self.assertTrue(table.remove("c"))  # at the start
        self.assertFalse(table.remove("c"))
        self.assertTrue(table.remove("a"))  # the last one
        self.assertEqual((len(table), list(table.array[0])), (0, []))

    def test_same_letters_in_another_order_do_not_collide(self):
        table = HashMap(8)
        words = ["abc", "acb", "bac", "bca", "cab", "cba"]
        self.assertEqual(len({table.hash(word) for word in words}), 6)

    def test_typing_mistakes_get_a_suggestion(self):
        self.assertEqual(look_up("iris"), "wisdom")
        self.assertEqual(look_up("lavendar"), "not in the list, did you mean lavender?")
        self.assertEqual(look_up("cactus"), "not in the list")
