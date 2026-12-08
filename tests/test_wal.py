import json
import pytest
import os
from quorumkv.engine.wal import WAL
def test_append_writes_lines(tmp_path):
    path = tmp_path / "wal.log"
    wal = WAL(path)
    wal.append({"op":"set", "key":"a", "value":"x y"})
    wal.append({"op":"del", "key":"a"})
    wal.close()
    lines = path.read_text(encoding="utf-8").splitlines()
    assert len(lines) == 2
    assert json.loads(lines[0]) == {"op": "set", "key": "a", "value": "x y"}
    assert json.loads(lines[1]) == {"op": "del", "key": "a"}

def test_replay_returns_records_in_order(tmp_path):
    path = tmp_path / "wal.log"
    wal = WAL(path)
    records = [
        {"op": "set", "key": "a", "value": "x y"},
        {"op": "set", "key": "b", "value": "z"},
        {"op": "del", "key": "a"},
    ]
    for r in records:
        wal.append(r)
    wal.close()
    assert list(wal.replay()) == records

TORN = '{"op": "set", "key": "a", "value": "x"}\n{"op": "set", "key": "b", "val'

def test_replay_ignores_torn_last_line(tmp_path):
    path = tmp_path / "wal.log"
    path.write_text(TORN, encoding="utf-8")
    wal = WAL(path)
    assert list(wal.replay()) == [{"op": "set", "key": "a", "value": "x"}]
    wal.close()

def test_replay_raises_on_corrupt_middle_line(tmp_path):
    path = tmp_path / "wal.log"
    path.write_text(
        '{"op": "set", "key": "a", "value": "x"}\n'
        'garbage\n'
        '{"op": "del", "key": "a"}\n',
        encoding="utf-8",
    )
    wal = WAL(path)
    with pytest.raises(json.JSONDecodeError):
        list(wal.replay())
    wal.close()

def test_append_after_torn_line_does_not_glue(tmp_path):
    path = tmp_path / "wal.log"
    path.write_text(TORN, encoding="utf-8")
    wal = WAL(path)
    wal.append({"op": "set", "key": "c", "value": "z"})
    wal.close()
    assert list(wal.replay()) == [
        {"op": "set", "key": "a", "value": "x"},
        {"op": "set", "key": "c", "value": "z"},
    ]

def test_fsync_flag_controls_fsync(tmp_path, monkeypatch):
    calls = []
    monkeypatch.setattr(os, "fsync", lambda fd: calls.append(fd))

    wal = WAL(tmp_path / "a.log", fsync=True)
    wal.append({"op": "del", "key": "a"})
    wal.close()
    assert len(calls) == 1

    wal = WAL(tmp_path / "b.log", fsync=False)
    wal.append({"op": "del", "key": "a"})
    wal.close()
    assert len(calls) == 1          # no new call