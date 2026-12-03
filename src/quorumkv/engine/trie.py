class TrieNode:
    def __init__(self):
        self.children = {}     # character -> next node
        self.is_end = False    # the tick mark