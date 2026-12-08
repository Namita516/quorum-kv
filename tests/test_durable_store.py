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