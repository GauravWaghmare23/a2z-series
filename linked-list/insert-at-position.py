class Node:
    def __init__(self,data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def append(self,data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def insert_at_front(self,data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert_at_position(self,data,pos):
        new_node = Node(data)
        if pos == 0:
            new_node.next = self.head
            self.head = new_node
            return
        current = self.head
        for _ in range(pos - 1):
            if not current:
                print("Position out of bounds")
            current = current.next
        if not current:
            print("Position out of bounds")
            return
        new_node.next = current.next
        current.next = new_node
        

    def search(self,target):
        current = self.head
        while current:
            if current.data == target:
                return current
            current = current.next
        return None

    def update(self,data,target):
        node = self.search(target)
        if node:
            node.data = data
            return True
        return False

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

ll.update(100,30)
ll.insert_at_position(30,2)

ll.display()
