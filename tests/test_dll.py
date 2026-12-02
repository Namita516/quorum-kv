from quorumkv.engine.dll import DoublyLinkedList
from quorumkv.engine.node import Node

def walk_forward(dll):
    order=[]
    current=dll.head.next
    while current is not dll.tail:
        order.append(current.key)
        current=current.next
    return order

def walk_backward(dll):
    order=[]
    current=dll.tail.prev
    while current is not dll.head:
        order.append(current.key)
        current=current.prev
    return order

def make_clean_list():
    head_node=Node("head", None)
    tail_node=Node("tail", None)
    dll=DoublyLinkedList(head_node, tail_node)
    return dll

def test_add_to_front():
    dll=make_clean_list()
    node_a=Node("A",1)
    node_b=Node("B",2)
    node_c=Node("C",3)
    dll.add_to_front(node_a)
    dll.add_to_front(node_b)
    dll.add_to_front(node_c)
    assert dll.head.next==node_c
    assert node_c.next==node_b
    order = walk_forward(dll)
    assert walk_backward(dll) == ["A", "B", "C"]
    assert order == ["C", "B", "A"]


def test_remove_middle():
    dll=make_clean_list()
    node_a=Node("A",1)
    node_b=Node("B",2)
    node_c=Node("C",3)
    dll.add_to_front(node_a)
    dll.add_to_front(node_b)
    dll.add_to_front(node_c)
    dll.remove_node(node_b)
    order=walk_forward(dll)
    assert order==["C","A"]
def test_remove_first_and_last():
    dll=make_clean_list()
    node_a=Node("A",1)
    node_b=Node("B",2)
    node_c=Node("C",3)
    dll.add_to_front(node_a)
    dll.add_to_front(node_b)
    dll.add_to_front(node_c)
    dll.remove_node(dll.head.next)
    dll.remove_node(dll.tail.prev)
    order=walk_forward(dll)
    assert order==["B"]
    assert dll.head.next==node_b
    assert dll.tail.prev==node_b
    assert node_b.next==dll.tail
    assert node_b.prev==dll.head
def test_pop_tail():
    dll = make_clean_list()
    node_a = Node("A", 1)
    node_b = Node("B", 2)
    dll.add_to_front(node_a) 
    dll.add_to_front(node_b)
    pop_node=dll.pop_tail()
    assert pop_node is node_a
    assert pop_node.key == "A"
    assert dll.tail.prev is node_b

def test_pop_tail_empty():
    dll=make_clean_list()
    pop_node=dll.pop_tail()
    assert pop_node  is None

def test_move_to_front():
    dll=make_clean_list()
    node_a=Node("A",1)
    node_b=Node("B",2)
    node_c=Node("C",3)
    dll.add_to_front(node_a)
    dll.add_to_front(node_b)
    dll.add_to_front(node_c)
    dll.move_to_front(node_a)
    order=walk_forward(dll)
    assert order==["A","C","B"]
    assert walk_backward(dll) == ["B", "C", "A"]

def test_remove_clears_pointers():
    dll=make_clean_list()
    node_a=Node("A",1)
    node_b=Node("B",2)
    dll.add_to_front(node_a)
    dll.add_to_front(node_b)
    dll.remove_node(node_b)
    assert node_b.prev is None
    assert node_b.next is None
    