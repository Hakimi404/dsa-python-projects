class Node:
    def __init__(self, value, next_node=None):
        self.value = value
        self.next_node = next_node


class LinkedList:
    """A singly linked list that can be looped over with `for`."""

    def __init__(self):
        self.head = None

    def insert(self, value):
        self.head = Node(value, self.head)

    def remove(self, value):
        """Take out the first equal value. Returns False if there is none."""
        before, node = None, self.head
        while node:
            if node.value == value:
                if before:
                    before.next_node = node.next_node
                else:
                    self.head = node.next_node
                return True
            before, node = node, node.next_node
        return False

    def __iter__(self):
        node = self.head
        while node:
            yield node.value
            node = node.next_node
