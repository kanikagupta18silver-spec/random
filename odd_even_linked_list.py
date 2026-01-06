class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def createLinkedList(l: list[int]):
    count = 0
    head = curr = ListNode(l[0])
    while count < len(l) - 1:                    # 1 2 3 4
        count += 1
        curr.next = ListNode(l[count])
        curr = curr.next

    curr.next = None
    return head

def oddEvenList( head: ListNode) -> ListNode:
    odd_list = odd = ListNode()
    even_list = even = ListNode()

    count = 0
    curr = head
    while curr:
        count += 1
        if not count % 2 == 0:
            odd.next = curr
            odd = odd.next
        else:
            even.next = curr
            even = even.next
        curr = curr.next

    odd.next = even_list.next
    even.next = None
    return head

def display(head: ListNode):
    curr = head
    l = []
    while curr:
        l.append(str(curr.val))
        curr = curr.next
    
    return ' -> '.join(l)


print(display(oddEvenList(createLinkedList([3, 5, 6, 7, 1, 4]))))


        
