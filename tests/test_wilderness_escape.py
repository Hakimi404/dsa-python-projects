import unittest
from unittest.mock import patch

from wilderness_escape.story import build_story


class StoryTest(unittest.TestCase):
    def test_every_ending(self):
        endings = {"11": "ESCAPED", "12": "LOST", "21": "ESCAPED", "22": "LOST"}
        for path, ending in endings.items():
            with patch("builtins.input", side_effect=["0", "x", *path]), patch("builtins.print"):
                self.assertIn(ending, build_story().traverse().story_piece)
