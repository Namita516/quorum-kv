from .store import Store
from .wal import WAL


class DurableStore:
    def __init__(self, capacity, wal_path, fsync=True):
        self._store = Store(capacity)
        self._wal = WAL(wal_path, fsync=fsync)
        self._recover()

    def _recover(self):
        for record in self._wal.replay():
            self._apply(record)

    def _apply(self, record):
        if record["op"] == "set":
            self._store.set(record["key"], record["value"])
        elif record["op"] == "del":
            self._store.delete(record["key"])

    def set(self, key, value):
        self._wal.append({"op": "set", "key": key, "value": value})
        self._store.set(key, value)

    def delete(self, key):
        self._wal.append({"op": "del", "key": key})
        self._store.delete(key)

    def get(self, key):
        return self._store.get(key)

    def keys(self, prefix=""):
        return self._store.keys(prefix)

    def close(self):
        self._wal.close()

    def __len__(self):
        return len(self._store)

    def __contains__(self, key):
        return key in self._store

    def compact(self):
        records = (
            {"op": "set", "key": k, "value": v}
            for k, v in self._store.items_oldest_first()
        )
        self._wal.rewrite(records)