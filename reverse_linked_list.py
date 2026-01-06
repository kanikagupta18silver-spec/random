class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def reverseList(head: ListNode) -> ListNode:
    rev_list = first =  ListNode()
    first.next = head
    last = first.next

    curr = head.next if head else None
    while curr:
        first.next = curr
        curr.next = last
        last = curr

    return rev_list.next
