class Stack:
    """A named stack built on a Python list."""

    def __init__(self, name):
        self.name = name
        self._items = []

    def push(self, item):
        self._items.append(item)

    def pop(self):
        return self._items.pop()

    def peek(self):
        return self._items[-1]

    def is_empty(self):
        return not self._items

    def __len__(self):
        return len(self._items)

    def __str__(self):
        return "{0}: {1}".format(self.name, self._items)
