class TreeNode:
    """One piece of the story, with the choices that follow it."""

    def __init__(self, story_piece, choices=None):
        self.story_piece = story_piece
        self.choices = choices or []

    def add_child(self, label, node):
        self.choices.append((label, node))

    def traverse(self):
        node = self
        print("\n" + node.story_piece)
        while node.choices:
            for number, (label, _) in enumerate(node.choices, start=1):
                print("  {0}) {1}".format(number, label))
            answer = input("Your choice: ")
            if not answer.isdigit() or not 1 <= int(answer) <= len(node.choices):
                print("Please enter a number from 1 to {0}.".format(len(node.choices)))
                continue
            node = node.choices[int(answer) - 1][1]
            print("\n" + node.story_piece)
        return node

    def paths(self, chosen=()):
        """Yield (choices, ending) for every way through the story."""
        if not self.choices:
            yield list(chosen), self.story_piece
        for label, node in self.choices:
            yield from node.paths((*chosen, label))
