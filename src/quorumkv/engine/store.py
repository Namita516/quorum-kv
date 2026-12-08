from .lru_cache import LRUCache
from .trie import Trie, TrieNode

class Store:
    def __init__(self, capacity):
        self._cache = LRUCache(capacity)
        self._trie = Trie()

    def set(self, key, value):
        evicted = self._cache.set(key, value)
        self._trie.insert(key)
        if evicted is not None:
            self._trie.delete(evicted)
        return evicted

    def get(self, key):
        return self._cache.get(key)

    def delete(self,key):
        removed = self._cache.delete(key)
        if removed:
            self._trie.delete(key)
        return removed

    def keys(self, prefix=""):
        return self._trie.keys_with_prefix(prefix)

    def __len__(self):
        return len(self._cache)

    def __contains__(self, key):
        return key in self._cache

    def items_oldest_first(self):
        return self._cache.items_oldest_first()