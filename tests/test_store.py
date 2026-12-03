import random
from quorumkv.engine.store import Store

def test_set_and_get():
    s = Store(3)
    s.set("user_1", "Namita")
    assert s.get("user_1") == "Namita"
    assert s.get("user_2") is None

def test_eviction():
    s = Store(2)
    s.set("user_1", "Namita")
    s.set("user_2", "Alice")
    s.set("order_7", "Bob")  
    assert "user_1" not in s
    assert s.keys("user_") == ["user_2"]
    assert s.keys("") == ["order_7", "user_2"]

def test_delete_remove_from_both():
    s = Store(3)
    s.set("user_1", "A")
    s.set("user_2", "B")
    assert s.delete("user_1") is True
    assert "user_1" not in s
    assert s.keys("user_") == ["user_2"]
    assert s.delete("user_1") is False   # already gone

def test_get_protects_key_from_eviction():
    s = Store(2)
    s.set("a1", 1)
    s.set("b1", 2)
    s.get("a1")                        # a1 is now the newest, b1 is the oldest
    s.set("c1", 3)                     # evicts b1
    assert "b1" not in s
    assert s.keys("") == ["a1", "c1"]


def test_update_existing_does_not_evict():
    s = Store(2)
    s.set("a1", 1)
    s.set("b1", 2)
    assert s.set("a1", 99) is None     # nothing evicted
    assert s.get("a1") == 99
    assert len(s) == 2
    assert s.keys("") == ["a1", "b1"]


def test_trie_matches_cache():
    random.seed(7)
    s = Store(5)
    for _ in range(1000):
        key = f"k{random.randint(0, 9)}"
        op = random.choice(["set", "get", "delete"])
        if op == "set":
            s.set(key, "v")
        elif op == "get":
            s.get(key)
        else:
            s.delete(key)
        assert set(s.keys("")) == set(s._cache._map.keys())
        assert len(s) <= 5
