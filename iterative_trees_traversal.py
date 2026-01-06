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


def iterative_dfs(root):
    stk = [root]
    while stk:
        node = stk.pop()
        print(node)

        if node.right: 
            stk.append(node.right)
        
        if node.left: 
            stk.append(node.left)

# iterative_dfs(a)

from collections import deque

def iterative_bfs(root):
    q = deque([root])

    while q:
        node = q.popleft()
        print(node)

        if node.left: q.append(node.left)
        if node.right: q.append(node.right)

iterative_bfs(a)


