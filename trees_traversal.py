#       1
#     2    3
#  4   5  10

class Node:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

    def __repr__(self):
        return str(self.val)

a = Node(1)
b = Node(2)
c = Node(3)
d = Node(4)
e = Node(5)
f = Node(10)
a.left = b
a.right = c
b.left = d
b.right = e
c.left = f

def pre_order(root):
    if not root:
        return
    print(root)
    if root.left:
        pre_order(root.left)
    if root.right:
        pre_order(root.right)

# pre_order(a)

def in_order(root):
    if not root:
        return
    if root.left:
        in_order(root.left)
    print(root)
    if root.right:
        in_order(root.right)

# in_order(a)

# left
# right
# node

def post_order(root):
    if not root:
        return
    if root.left:
        post_order(root.left)
    if root.right:
        post_order(root.right)
    print(root)

post_order(a)


