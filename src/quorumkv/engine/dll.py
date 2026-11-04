from .node import Node

class DoublyLinkedList:
    def __init__(self, head, tail):
        self.head = head
        self.tail = tail
        self.head.next = self.tail
        self.tail.prev = self.head
    def add_to_front(self,node):
        first_node=self.head.next
        self.head.next=node
        node.prev=self.head
        node.next=first_node
        first_node.prev=node
    def remove_node(self,node):
        before=node.prev
        after=node.next
        before.next=after
        after.prev=before
    def pop_tail(self):
        if self.tail.prev is self.head:
            return None
        else:
            lastnode=self.tail.prev
            self.remove_node(lastnode)
            return lastnode


