import json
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