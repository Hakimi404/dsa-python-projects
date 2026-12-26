import unittest
from unittest.mock import patch

from towers_of_hanoi.game import move, play
from towers_of_hanoi.stack import Stack


class HanoiTest(unittest.TestCase):
    def test_rules(self):
        a, b = Stack("A"), Stack("B")
        self.assertFalse(move(a, b))
        a.push(2)
        b.push(1)
        self.assertFalse(move(a, b))
        self.assertTrue(move(b, a))

    def test_full_game_with_wrong_inputs(self):
        answers = ["2", "x", "3", "M", "L", "?"] + list("LRLMRMLRMLMRLR")
        with patch("builtins.input", side_effect=answers), patch("builtins.print") as out:
            play()
        self.assertIn("Done in 7 moves. The optimum is 7.", out.call_args[0][0])
