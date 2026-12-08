import json
import os


class WAL:
    def __init__(self, path, fsync=True):
        self.path = path
        tmp = str(path) + ".tmp"
        if os.path.exists(tmp):
            os.remove(tmp)
        self._fsync = fsync 
        self._truncate_torn_tail()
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
            lines = f.readlines()
        for i, line in enumerate(lines):
            try:
                record = json.loads(line)          # ★
            except json.JSONDecodeError:           # ★
                if i == len(lines) - 1:            # ★ last line = torn write
                    return                         # stop quietly
                raise                              # ★ middle line = real corruption
            yield record

    def _truncate_torn_tail(self):
        if not os.path.exists(self.path):
            return
        with open(self.path, "rb") as f:
            data = f.read()
        if data and not data.endswith(b"\n"):      # last line has no newline = torn
            keep = data.rfind(b"\n") + 1           # keep everything up to the last full line
            with open(self.path, "r+b") as f:
                f.truncate(keep)

    def append(self, record):
        line = json.dumps(record)
        self._file.write(line + "\n")
        self._file.flush()
        if self._fsync:                           # ★
            os.fsync(self._file.fileno())

    def rewrite(self, records):
        tmp_path = str(self.path) + ".tmp"
        with open(tmp_path, "w", encoding="utf-8") as f:
            for record in records:
                f.write(json.dumps(record) + "\n")
            f.flush()
            os.fsync(f.fileno())                   # snapshot fully on disk first
        self._file.close()
        os.replace(tmp_path, self.path)            # ★ atomic swap
        self._file = open(self.path, "a", encoding="utf-8")