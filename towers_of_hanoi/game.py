"""Towers of Hanoi in the terminal, with three stacks as the rods.

python -m towers_of_hanoi.game
python -m towers_of_hanoi.game --solve 3
"""

import argparse

from towers_of_hanoi.stack import Stack


def optimal_moves(num_disks):
    return 2 ** num_disks - 1


def move(from_stack, to_stack):
    """Move the top disk. Returns False if the rules do not allow it."""
    if from_stack.is_empty():
        return False
    if not to_stack.is_empty() and from_stack.peek() > to_stack.peek():
        return False
    to_stack.push(from_stack.pop())
    return True


def solve(num_disks, source="L", target="R", spare="M"):
    """Return the shortest solution as a list of (from, to) moves."""
    if num_disks == 0:
        return []
    return (solve(num_disks - 1, source, spare, target)
            + [(source, target)]
            + solve(num_disks - 1, spare, target, source))


def ask_disks():
    while True:
        answer = input("How many disks do you want to play with? (3 or more) ")
        if answer.isdigit() and int(answer) >= 3:
            return int(answer)
        print("Enter a number greater than or equal to 3.")


def ask_stack(question, stacks):
    choices = {stack.name[0]: stack for stack in stacks}
    options = ", ".join("{0} = {1}".format(key, s.name) for key, s in choices.items())
    while True:
        answer = input("{0} ({1}, Q = quit) ".format(question, options)).strip().upper()
        if answer == "Q":
            return None
        if answer in choices:
            return choices[answer]


def play():
    left, middle, right = stacks = [Stack("Left"), Stack("Middle"), Stack("Right")]
    num_disks = ask_disks()
    for disk in range(num_disks, 0, -1):
        left.push(disk)
    print("The fastest solution takes {0} moves.".format(optimal_moves(num_disks)))

    moves = 0
    while len(right) != num_disks:
        print()
        for stack in stacks:
            print(stack)
        source = ask_stack("Move from?", stacks)
        # "is None", because an empty rod has the length 0 and would count as False
        target = None if source is None else ask_stack("Move to?", stacks)
        if target is None:
            print("\nStopped after {0} moves.".format(moves))
            return
        if move(source, target):
            moves += 1
        else:
            print("Invalid move, try again.")

    print("\nDone in {0} moves. The optimum is {1}.".format(moves, optimal_moves(num_disks)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Towers of Hanoi")
    parser.add_argument("--solve", type=int, choices=range(1, 11), metavar="DISKS",
                        help="print the shortest solution for 1 to 10 disks")
    disks = parser.parse_args().solve
    if disks:
        for number, (source, target) in enumerate(solve(disks), start=1):
            print("{0}. {1} -> {2}".format(number, source, target))
    else:
        play()
