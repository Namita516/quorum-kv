from quorumkv.engine.trie import TrieNode

def test_new_node_is_empty():
    node = TrieNode()
    assert node.children == {}
    assert node.is_end is False