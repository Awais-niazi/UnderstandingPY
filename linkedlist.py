#class Node:
#     def __init__(self, data):
#          self.data = data
#          self.next = None
#
#node1 = Node(1)
#node2 = Node(2)
#node3 = Node(3)
#
#node1.next = node2
#node2.next = node3
#
#current = node1
#
#while current:
#     print(current.data)
#     current = current.next


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        current = self.head
        while current.next is not None:
            current = current.next
        current.next = new_node

    def traverse(self):
        current = self.head
        while current:
            print(current.data)
            current = current.next

# run it
ll = LinkedList()
ll.append(1)
ll.append(2)
ll.append(3)
ll.traverse()