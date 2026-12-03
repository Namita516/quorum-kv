class TrieNode:
    def __init__(self):
        self.children = {}     # character -> next node
        self.is_end = False    # the tick mark

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, key):
        node = self.root
        for char in key:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end = True

    def contains(self, key):
        node = self.root
        for char in key:
            if char not in node.children:
                return False
            node = node.children[char]
        return node.is_end

    def keys_with_prefix(self, prefix):
        node = self.root
        for char in prefix:
            if char not in node.children:
                return []
            node = node.children[char]
        result = []
        self._collect(node, prefix, result)
        return sorted(result)

    def _collect(self, node, prefix, result):
        if node.is_end:
            result.append(prefix)
        for char, child_node in node.children.items():
            self._collect(child_node, prefix + char, result)

    def delete(self, key):
        node = self.root
        for char in key:
            if char not in node.children:
                return False
            node = node.children[char]
        if not node.is_end:
            return False
        node.is_end = False
        return True