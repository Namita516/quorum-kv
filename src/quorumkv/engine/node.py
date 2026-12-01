class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None
        
    def __repr__(self):
        return f"Node({self.key}, {self.value})"
    