# quorum-kv

An async, distributed key-value store with Raft consensus, built from scratch in Python.

## Status (work in progress)

- [x] Doubly linked list
- [x] LRU cache with O(1) get/set/delete
- [ ] Trie for prefix search
- [ ] Write-ahead log
- [ ] asyncio TCP server and rate limiter
- [ ] Raft consensus cluster
- [ ] Docker Compose cluster and benchmarks
- [ ] AIOps agent

## Running the tests

    pip install -e ".[dev]"
    pytest