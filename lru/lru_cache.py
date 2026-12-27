class Node:
  def __init__(self, key, val, _next=None, _prev=None):
    self.key = key
    self.val = val
    self._next = _next
    self._prev = _prev

class LRUCache(object):
  def __init__(self, capacity):
    self.cap = capacity
    self.cache = {}

  # linked list to keep track of LRU order
    self._left = Node(0, 0)
    self._right = Node(0, 0)
    # _left is for Least Recently Used (LRU)
    # _right is for Most Recently Used (MRU)
    self._left._next, self._right._prev = self._right, self._left

  def remove(self, node):
    _prev, _next = node._prev, node._next
    _prev._next, _next._prev = _next, _prev
    node._prev = node._next = None

  # insert node at _right
  def insert(self, node):
    _prev, _next = self._right._prev, self._right
    _prev._next = node
    _next._prev = node

    node._next = _next
    node._prev = _prev

  def get(self, key):
    if key in self.cache:
      node = self.cache[key]
      # remove from the current position and insert at the _right (MRU)
      self.remove(node)
      self.insert(node)
      return node.val
    return -1

  def put(self, key, value):
    if key in self.cache:
      self.remove(self.cache[key])
    node = Node(key, value)
    self.cache[key] = node
    self.insert(node)

    if len(self.cache) > self.cap:
      # evict the least recently used (LRU) node
      lru = self._left._next
      self.remove(lru)
      del self.cache[lru.key]

obj = LRUCache(2)

obj.put(2, 2)
print(obj.get(2))
# 2
print(obj.get(1))
# -1

obj.put(1, 1)
print(obj.get(1))
# 1

obj.put(4, 4)
# 2 was evicted
print(obj.get(2))
# -1
print(obj.get(1))
# 1
print(obj.get(4))
# 4

obj.put(3, 3)
# 1 was evicted
print(obj.get(1))
# -1
print(obj.get(3))
# 3
