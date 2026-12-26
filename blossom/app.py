"""Look up the meaning of a flower: python -m blossom.app daisy"""

import sys
from difflib import get_close_matches

from blossom.flowers import FLOWERS
from blossom.hash_map import HashMap


def build_map():
    blossom = HashMap(len(FLOWERS))
    for name, meaning in FLOWERS:
        blossom.assign(name, meaning)
    return blossom


def look_up(flower):
    meaning = build_map().retrieve(flower)
    if meaning:
        return meaning
    similar = get_close_matches(flower, [name for name, _ in FLOWERS], n=1)
    return "not in the list" + (", did you mean {0}?".format(similar[0]) if similar else "")


if __name__ == "__main__":
    flower = " ".join(sys.argv[1:]).lower() or "daisy"
    print("{0}: {1}".format(flower, look_up(flower)))
