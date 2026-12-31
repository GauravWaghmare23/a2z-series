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

    def insert_at_front(self,data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

ll = LinkedList()

nums = [1,2,3,4,5,6,7,8]

for i in range(len(nums)):
    ll.append(nums[i])

ll.insert_at_front(10)

current = ll.head

while current:
    print(current.data, end=" -> ")
    current = current.next

print(None)