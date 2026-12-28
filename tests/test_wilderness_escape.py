import unittest
from unittest.mock import patch

from wilderness_escape.story import build_story, main


class StoryTest(unittest.TestCase):
    def test_every_ending(self):
        endings = {"11": "ESCAPED", "12": "LOST", "21": "ESCAPED", "22": "LOST"}
        for path, ending in endings.items():
            with patch("builtins.input", side_effect=["0", "x", *path]), patch("builtins.print"):
                self.assertIn(ending, build_story().traverse().story_piece)

    def test_play_twice_and_spoilers(self):
        with patch("sys.argv", ["story"]), patch("builtins.input", side_effect=["1", "1", "y", "2", "2", "n"]), \
                patch("builtins.print") as out:
            main()
        self.assertIn("LOST", out.call_args[0][0])
        with patch("sys.argv", ["story", "--spoilers"]), patch("builtins.print") as out:
            main()
        self.assertEqual(out.call_count, 4)

    def test_paths_lists_every_ending(self):
        paths = list(build_story().paths())
        self.assertEqual(len(paths), 4)
        self.assertEqual(paths[0][0], ["Climb down towards the water", "Cross the bridge"])
        self.assertEqual(sum("ESCAPED" in ending for _, ending in paths), 2)
