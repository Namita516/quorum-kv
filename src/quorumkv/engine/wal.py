import json
import os


class WAL:
    def __init__(self, path):
        self.path = path
        self._file = open(path, "a", encoding="utf-8")

    def append(self, record):
        line = json.dumps(record)
        self._file.write(line + "\n")
        self._file.flush()
        os.fsync(self._file.fileno())

    def close(self):
        self._file.close()

    def replay(self):
        with open(self.path, "r", encoding="utf-8") as f:
            for line in f:
                yield json.loads(line)