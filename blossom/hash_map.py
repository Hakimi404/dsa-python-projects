from blossom.linked_list import LinkedList


class HashMap:
    """A hash map that handles collisions with separate chaining."""

    def __init__(self, size):
        self.array_size = size
        self.array = [LinkedList() for _ in range(size)]

    def hash(self, key):
        return sum(key.encode())

    def compress(self, hash_code):
        return hash_code % self.array_size

    def _chain(self, key):
        return self.array[self.compress(self.hash(key))]

    def assign(self, key, value):
        chain = self._chain(key)
        for item in chain:
            if item[0] == key:
                item[1] = value
                return
        chain.insert([key, value])

    def retrieve(self, key):
        for item in self._chain(key):
            if item[0] == key:
                return item[1]
        return None
