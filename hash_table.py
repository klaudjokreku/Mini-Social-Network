"""Custom hash table implementation using separate chaining."""


class HashTable:
    """A simple hash table for storing users by username."""

    def __init__(self, size=100):
        self.size = size
        self.table = [None] * size

    def _hash(self, key):
        return hash(key) % self.size

    def put(self, key, value):
        """Insert or update a key-value pair."""
        index = self._hash(key)
        if self.table[index] is None:
            self.table[index] = []

        for i, (existing_key, _) in enumerate(self.table[index]):
            if existing_key == key:
                self.table[index][i] = (key, value)
                return

        self.table[index].append((key, value))

    def get(self, key):
        """Return the value for a key, or None if the key does not exist."""
        index = self._hash(key)
        if self.table[index] is None:
            return None

        for existing_key, value in self.table[index]:
            if existing_key == key:
                return value
        return None

    def remove(self, key):
        """Remove a key-value pair if it exists."""
        index = self._hash(key)
        if self.table[index] is None:
            return False

        for i, (existing_key, _) in enumerate(self.table[index]):
            if existing_key == key:
                self.table[index].pop(i)
                return True
        return False
