from quorumkv.engine.durable_store import DurableStore


def test_recovers_after_restart(tmp_path):
    path = tmp_path / "wal.log"
    s1 = DurableStore(3, path)
    s1.set("a", "x y")
    s1.set("b", "z")
    s1.delete("a")
    s1.close()

    s2 = DurableStore(3, path)          # "restart"
    assert s2.get("b") == "z"
    assert "a" not in s2
    assert s2.keys("") == ["b"]
    s2.close()


def test_eviction_is_replayed_the_same_way(tmp_path):
    path = tmp_path / "wal.log"
    s1 = DurableStore(2, path)
    s1.set("a", 1)
    s1.set("b", 2)
    s1.set("c", 3)                      # evicts a
    s1.close()

    s2 = DurableStore(2, path)
    assert s2.keys("") == ["b", "c"]
    s2.close()


def test_recovery_does_not_grow_the_log(tmp_path):
    path = tmp_path / "wal.log"
    s1 = DurableStore(3, path)
    s1.set("a", 1)
    s1.close()
    lines_before = len(path.read_text(encoding="utf-8").splitlines())

    s2 = DurableStore(3, path)
    s2.close()
    lines_after = len(path.read_text(encoding="utf-8").splitlines())
    assert lines_before == lines_after

def count_lines(path):
    return len(path.read_text(encoding="utf-8").splitlines())


def test_compact_shrinks_log_and_keeps_data(tmp_path):
    path = tmp_path / "wal.log"
    s = DurableStore(5, path)
    for i in range(20):
        s.set("a", i)                  # 20 lines, only the last matters
    s.set("b", "keep")
    s.delete("b")
    s.compact()
    assert count_lines(path) == 1      # only "a" remains
    s.close()

    s2 = DurableStore(5, path)
    assert s2.get("a") == 19
    assert "b" not in s2
    s2.close()


def test_compact_preserves_recency_order(tmp_path):
    path = tmp_path / "wal.log"
    s = DurableStore(3, path)
    s.set("a", 1)
    s.set("b", 2)
    s.set("c", 3)
    s.get("a")                         # a is now newest, b is oldest
    s.compact()
    s.close()

    s2 = DurableStore(3, path)
    s2.set("d", 4)                     # full: must evict b, not a
    assert "b" not in s2
    assert "a" in s2
    s2.close()


def test_writes_after_compact_still_logged(tmp_path):
    path = tmp_path / "wal.log"
    s = DurableStore(3, path)
    s.set("a", 1)
    s.compact()
    s.set("z", 9)
    s.close()

    s2 = DurableStore(3, path)
    assert s2.get("z") == 9
    assert s2.get("a") == 1
    s2.close()