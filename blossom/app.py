"""Look up the meaning of a flower: python -m blossom.app daisy"""

import sys

from blossom.flowers import FLOWERS
from blossom.hash_map import HashMap


def build_map():
    blossom = HashMap(len(FLOWERS))
    for name, meaning in FLOWERS:
        blossom.assign(name, meaning)
    return blossom


if __name__ == "__main__":
    flower = " ".join(sys.argv[1:]).lower() or "daisy"
    print("{0}: {1}".format(flower, build_map().retrieve(flower) or "not in the list"))
