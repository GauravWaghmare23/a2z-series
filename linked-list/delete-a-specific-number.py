class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def search(self, target):
        current = self.head
        while current:
            if current.data == target:
                return current
            current = current.next
        return None

    def update(self, data, target):
        node = self.search(target)
        if node:
            node.data = data
            return True
        return False

    def delete_front(self):
        if not self.head:
            return
        self.head = self.head.next

    def delete_end(self):
        if not self.head:
            return
        if not self.head.next:
            self.head = None
            return
        prev = None
        current = self.head
        while current.next:
            prev = current
            current = current.next
        prev.next = None

    def delete_specific_number(self,target):
        if not self.head:
            return
        if self.head.data == target:
            self.head = self.head.next
        current = self.head
        prev = None
        while current and current.data != target:
            prev = current
            current = current.next
        prev.next = current.next

    def display(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print(None)

ll = LinkedList()

ll.append(10)
ll.append(20)
ll.append(30)
ll.append(40)
ll.append(50)

ll.display()

ll.update(100, 30)
ll.display()

ll.delete_front()
ll.display()

ll.delete_end()
ll.display()

ll.delete_specific_number(100)
ll.display()
