# quorum-kv

An async, distributed key-value store with Raft consensus, built from scratch in Python.

## Status (work in progress)

### Layer 1: In-memory storage engine
- [x] Doubly linked list
- [x] LRU cache with O(1) get/set/delete
- [x] Trie for prefix search
- [x] Store (keeps cache and trie in sync)

### Layer 2: Durability
- [ ] Write-ahead log and crash recovery

### Layer 3: Networking
- [ ] asyncio TCP server
- [ ] Token bucket rate limiter

### Layer 4: Distribution
- [ ] Raft leader election
- [ ] Raft log replication
- [ ] Docker Compose cluster, benchmarks, chaos test

### Layer 5: Automation
- [ ] AIOps agent

## Running the tests

    pip install -e ".[dev]"
    python -m pytest