import random
import pytest
from quorumkv.engine.lru_cache import LRUCache

def test_set_then_get():
    cache = LRUCache(2)
    cache.set("A", 1)
    assert cache.get("A") == 1
    assert cache.get("Z") is None

def test_evicts_oldest():
    cache = LRUCache(2)
    cache.set("A", 1)
    cache.set("B", 2)
    cache.set("C", 3)  
    assert cache.get("A") is None
    assert cache.get("B") == 2
    assert cache.get("C") == 3
    assert "A" not in cache
    assert "B" in cache
def test_get_protects_key():
    cache = LRUCache(2)
    cache.set("A", 1)
    cache.set("B", 2)
    cache.get("A")
    cache.set("C", 3)
    assert "B" not in cache   # B was the oldest, so it was evicted
    assert "A" in cache       # A was rescued by get
    assert "C" in cache

def test_update_existing_no_evict():
    cache = LRUCache(2)
    cache.set("A", 1)
    cache.set("B", 2)
    cache.set("A", 99)
    assert cache.get("A") == 99
    assert len(cache) == 2
    assert cache.get("B") == 2

def test_delete_key():
    cache = LRUCache(2)
    cache.set("A", 1)
    assert cache.delete("A") is True
    assert len(cache)==0
    assert cache.delete("A") is False
    cache.set("A",1)
    assert cache.get("A") == 1

def test_invalid_capacity():
    with pytest.raises(ValueError):
        LRUCache(0)
    with pytest.raises(ValueError):
        LRUCache(-1)

def test_set_returns_evicted_key():
    cache = LRUCache(1)
    assert cache.set("A", 1) is None
    assert cache.set("B", 2) == "A"

def list_keys(cache):
    keys = []
    current = cache._list.head.next
    while current is not cache._list.tail:
        keys.append(current.key)
        current = current.next
    return keys
def test_dict_and_list_stay_in_sync():
    random.seed(42)
    c = LRUCache(5)

    for _ in range(1000):
        op = random.choice(["set", "get", "delete"])
        key = random.randint(0,9)
        if op == "set":
            c.set(key, "value")
        elif op == "get":
            c.get(key)
        else:
            c.delete(key)

        keys_in_list = list_keys(c)
        assert set(keys_in_list) == set(c._map.keys())
        assert len(keys_in_list) == len(c._map)
        assert len(c) <= 5

def test_items_oldest_first():
    cache = LRUCache(3)
    cache.set("A", 1)
    cache.set("B", 2)
    cache.set("C", 3)
    assert list(cache.items_oldest_first())==[("A",1),("B",2),("C",3)]
