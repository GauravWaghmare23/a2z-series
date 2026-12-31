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


def arr_to_linkedList(arr):
    ll = LinkedList()
    for i in range(len(arr)):
        ll.append(arr[i])
    return ll.head

nums = [1,2,3,4,5,6,7,8]
current = arr_to_linkedList(nums)
while current:
    print(current.data, end=" -> ")
    current = current.next

print(None)