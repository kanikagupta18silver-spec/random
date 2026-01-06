class SinglyNode:
    def __init__(self, val, next = None):
        self.val = val
        self.next = next

    def __str__(self):
        return str(self.val)
    
head = SinglyNode(1)
B = SinglyNode(2)
C = SinglyNode(3)

head.next = B
B.next = C



def display(head):
    curr = head
    list = []
    while curr:
        list.append(str(curr.val))
        curr = curr.next
    print(" -> ".join(list))

display(head)


def search(head, val):
    curr = head
    while curr:
        if curr.val == val:
            return True
        curr = curr.next
    
    return False

print(search(head, 5))
print(search(head, 3))

def space():
    print("\n")
    print("\n")

space()

class DoublyNode:
    
    def __init__(self, val, next = None, prev = None):
        self.val = val
        self.next = next
        self.prev = prev

    def __str__(self):
        return str(self.val)
    

Head = Tail =  DoublyNode(4)
print(Tail)

#takes O(1) time
def insert_at_beginning(head, tail, val):
    new_node = DoublyNode(5, next = head)
    head.prev = new_node
    return new_node, tail

Head, Tail = insert_at_beginning(Head, Tail, 5)
display(Head)

#takes O(1) time

def insert_at_end(haed, tail, val):
    new_node = DoublyNode(val, prev = tail)
    tail.next = new_node
    return new_node

Tail = insert_at_end(Head, Tail, 7)
space()
display(Head)
