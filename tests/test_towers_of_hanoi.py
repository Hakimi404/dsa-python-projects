import unittest
from unittest.mock import patch

from towers_of_hanoi.game import move, optimal_moves, play, solve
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

    def test_quit_in_the_middle(self):
        for answers in (["3", "L", "R", "q"], ["3", "L", "R", "L", " Q "]):
            with patch("builtins.input", side_effect=answers), patch("builtins.print") as out:
                play()
            self.assertIn("Stopped after 1 moves.", out.call_args[0][0])

    def test_solver_is_legal_and_optimal(self):
        for num_disks in range(1, 8):
            rods = {name: Stack(name) for name in "LMR"}
            for disk in range(num_disks, 0, -1):
                rods["L"].push(disk)
            steps = solve(num_disks)
            for source, target in steps:
                self.assertTrue(move(rods[source], rods[target]))
            self.assertEqual(len(rods["R"]), num_disks)
            self.assertEqual(len(steps), optimal_moves(num_disks))
