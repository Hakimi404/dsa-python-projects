from blossom.linked_list import LinkedList


class HashMap:
    """A hash map that handles collisions with separate chaining.

    The array doubles when it holds more items than slots, so chains stay short.
    """

    def __init__(self, size):
        self.array_size = size
        self.count = 0
        self.array = [LinkedList() for _ in range(size)]

    def hash(self, key):
        """The position of each letter counts, so "ab" and "ba" get different numbers."""
        result = 0
        for byte in key.encode():
            result = (result * 31 + byte) % 2 ** 32
        return result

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
        self.count += 1
        if self.count > self.array_size:
            self._grow()

    def remove(self, key):
        """Delete a key. Returns False if it was not there."""
        chain = self._chain(key)
        for item in chain:
            if item[0] == key:
                self.count -= 1
                return chain.remove(item)
        return False

    def _grow(self):
        items = [item for chain in self.array for item in chain]
        self.array_size *= 2
        self.array = [LinkedList() for _ in range(self.array_size)]
        for item in items:
            self._chain(item[0]).insert(item)

    def __len__(self):
        return self.count

    def retrieve(self, key):
        for item in self._chain(key):
            if item[0] == key:
                return item[1]
        return None
