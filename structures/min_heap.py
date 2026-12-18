class MinHeap:
   

    def __init__(self, items=None, key=None):
        self._key = key or (lambda x: x)
        self._data = []
        if items:  
            self._data = list(items)
            for i in range(len(self._data) // 2 - 1, -1, -1):
                self._sift_down(i)

    def __len__(self):
        return len(self._data)

    def is_empty(self):
        return not self._data

    def copy(self):
        new = MinHeap(key=self._key)
        new._data = list(self._data)
        return new

    def insert(self, item):  
        self._data.append(item)
        self._sift_up(len(self._data) - 1)

    def peek(self):  
        if not self._data:
            raise IndexError("peek from empty heap")
        return self._data[0]

    def extract_min(self): 
        if not self._data:
            raise IndexError("extract from empty heap")
        smallest = self._data[0]
        last = self._data.pop()
        if self._data:
            self._data[0] = last
            self._sift_down(0)
        return smallest

    def _sift_up(self, i):
        data, key = self._data, self._key
        while i > 0:
            parent = (i - 1) // 2
            if key(data[i]) < key(data[parent]):
                data[i], data[parent] = data[parent], data[i]
                i = parent
            else:
                break

    def _sift_down(self, i):
        data, key, n = self._data, self._key, len(self._data)
        while True:
            left, right, smallest = 2 * i + 1, 2 * i + 2, i
            if left < n and key(data[left]) < key(data[smallest]):
                smallest = left
            if right < n and key(data[right]) < key(data[smallest]):
                smallest = right
            if smallest == i:
                break
            data[i], data[smallest] = data[smallest], data[i]
            i = smallest
