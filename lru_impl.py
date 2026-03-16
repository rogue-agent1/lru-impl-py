"""LRU Cache — doubly-linked list + hash map."""
class Node:
    def __init__(self, key=0, val=0):
        self.key, self.val = key, val
        self.prev = self.next = None

class LRUCache:
    def __init__(self, capacity):
        self.cap = capacity; self.cache = {}
        self.head, self.tail = Node(), Node()
        self.head.next = self.tail; self.tail.prev = self.head
    def _remove(self, node):
        node.prev.next = node.next; node.next.prev = node.prev
    def _add(self, node):
        node.prev = self.tail.prev; node.next = self.tail
        self.tail.prev.next = node; self.tail.prev = node
    def get(self, key):
        if key not in self.cache: return -1
        node = self.cache[key]; self._remove(node); self._add(node)
        return node.val
    def put(self, key, val):
        if key in self.cache:
            self._remove(self.cache[key])
        node = Node(key, val); self._add(node); self.cache[key] = node
        if len(self.cache) > self.cap:
            lru = self.head.next; self._remove(lru); del self.cache[lru.key]

if __name__ == "__main__":
    lru = LRUCache(2)
    lru.put(1, 1); lru.put(2, 2)
    assert lru.get(1) == 1
    lru.put(3, 3)
    assert lru.get(2) == -1
    lru.put(4, 4)
    assert lru.get(1) == -1
    assert lru.get(3) == 3
    assert lru.get(4) == 4
    print("LRU cache: all operations correct")
    print("All tests passed!")
