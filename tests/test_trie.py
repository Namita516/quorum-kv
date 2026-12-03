from quorumkv.engine.trie import Trie, TrieNode

def test_new_node_is_empty():
    node = TrieNode()
    assert node.children == {}
    assert node.is_end is False

def test_insert_single_key():
    trie = Trie()
    trie.insert("cat")
    node = trie.root.children["c"].children["a"].children["t"]
    assert node.is_end is True
    assert trie.root.children["c"].is_end is False

def test_contains_existing_key():
    trie = Trie()
    trie.insert("cat")
    assert trie.contains("cat") is True
    assert trie.contains("ca") is False
    assert trie.contains("dog") is False

def test_keys_with_prefix():
    trie = Trie()
    trie.insert("user_1")
    trie.insert("user_2")
    trie.insert("order_7")
    assert trie.keys_with_prefix("user_") == ["user_1", "user_2"]
    assert trie.keys_with_prefix("zzz") == []
    assert trie.keys_with_prefix("") == ["order_7", "user_1", "user_2"]

def test_delete_existing_key():
    trie = Trie()
    trie.insert("user")
    trie.insert("user_1")
    assert trie.delete("user") is True
    assert trie.contains("user") is False
    assert trie.contains("user_1") is True
    