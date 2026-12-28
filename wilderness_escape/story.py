"""A small choose-your-own-adventure story, stored as a tree.

python -m wilderness_escape.story
python -m wilderness_escape.story --spoilers    (lists every ending)
"""

import sys
from wilderness_escape.tree import TreeNode


def build_story():
    root = TreeNode("Fog rolls over the ridge and your map is soaked. Below you, water is rushing.")
    river = TreeNode("You reach a river. An old rope bridge sways above it.")
    cave = TreeNode("You find a dry cave. Something is glowing further in.")
    root.add_child("Climb down towards the water", river)
    root.add_child("Look for shelter", cave)

    river.add_child("Cross the bridge", TreeNode(
        "A plank snaps, but you make it. On the other side is a road. YOU ESCAPED."))
    river.add_child("Follow the river upstream", TreeNode(
        "The river ends at a waterfall and it is getting dark. YOU ARE STILL LOST."))
    cave.add_child("Walk towards the glow", TreeNode(
        "It is the campfire of two rangers. They drive you home. YOU ESCAPED."))
    cave.add_child("Stay at the entrance", TreeNode(
        "The fog is even thicker in the morning. YOU ARE STILL LOST."))
    return root


def main():
    if "--spoilers" in sys.argv[1:]:
        for choices, ending in build_story().paths():
            print("{0}\n  {1}\n".format(" > ".join(choices), ending))
        return
    while True:
        build_story().traverse()
        if input("\nTry another way? y/n ").strip().lower() != "y":
            break


if __name__ == "__main__":
    main()
