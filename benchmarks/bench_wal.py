import os
import tempfile
import time

from quorumkv.engine.wal import WAL


def run(fsync, n):
    with tempfile.TemporaryDirectory() as d:
        wal = WAL(os.path.join(d, "wal.log"), fsync=fsync)
        start = time.perf_counter()
        for i in range(n):
            wal.append({"op": "set", "key": f"k{i}", "value": "v"})
        elapsed = time.perf_counter() - start
        wal.close()
    return elapsed


if __name__ == "__main__":
    n = 1000
    for flag in (False, True):
        t = run(flag, n)
        print(f"fsync={flag}: {t:.3f}s total, {n / t:,.0f} writes/s, {t / n * 1000:.3f} ms/write")