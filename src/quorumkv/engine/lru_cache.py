from .dll import DoublyLinkedList
from .node import Node

class LRUCache:
    def __init__(self, capacity: int):
        if capacity <= 0:
            raise ValueError("Capacity must be positive")
        self.capacity =capacity
        self._map = {}
        self._list = DoublyLinkedList(Node("head", None), Node("tail", None))

    def get(self, key):
        node = self._map.get(key)
        if node is None:
            return None
        self._list.move_to_front(node)
        return node.value
    def set(self, key, value):
        node = self._map.get(key)
        if node is not None:
            node.value = value
            self._list.move_to_front(node)
            return None
        
        evicted_key = None
        if (len(self._map) >= self.capacity):
            lru = self._list.pop_tail()
            del self._map[lru.key]
            evicted_key = lru.key

        new_node = Node(key,value)
        self._map[key] = new_node
        self._list.add_to_front(new_node)
        return evicted_key

    def delete(self, key):
        node = self._map.pop(key, None)
        if node is None:
            return False
        self._list.remove_node(node)
        return True
    def __contains__(self, key):
        return key in self._map

    def __len__(self):
        return len(self._map)

    def items_oldest_first(self):
        node = self._list.tail.prev
        while node is not self._list.head:
            yield node.key, node.value
            node = node.prev