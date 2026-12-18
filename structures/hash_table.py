class HashTable:
    def __init__(self, capacity=16, max_load=0.75):
        self._capacity = capacity
        self._max_load = max_load
        self._buckets = [[] for _ in range(capacity)]  
        self._size = 0  

    def __len__(self):
        return self._size

    def __contains__(self, key):
        return self._find(key) is not None

    def _hash(self, key):
        h = 0
        for ch in str(key):
            h = (h * 31 + ord(ch)) % (2 ** 32)
        return h % self._capacity

    def _find(self, key):
        for entry in self._buckets[self._hash(key)]:
            if entry[0] == key:
                return entry
        return None

    def insert(self, key, value):
        entry = self._find(key)
        if entry:
            entry[1].append(value)
            return
        self._buckets[self._hash(key)].append([key, [value]])
        self._size += 1
        if self._size / self._capacity > self._max_load:
            self._resize()

    def search(self, key):
        entry = self._find(key)
        return list(entry[1]) if entry else []

    def delete(self, key):
        bucket = self._buckets[self._hash(key)]
        for i, entry in enumerate(bucket):
            if entry[0] == key:
                del bucket[i]
                self._size -= 1
                return True
        return False

    def keys(self):
        return [entry[0] for bucket in self._buckets for entry in bucket]

    def _resize(self):
        old = self._buckets
        self._capacity *= 2
        self._buckets = [[] for _ in range(self._capacity)]
        for bucket in old:
            for entry in bucket:
                self._buckets[self._hash(entry[0])].append(entry)
