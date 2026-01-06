class Treennode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

    def __str__(self):
        return str(self.val)

# To convert a binary tree into a binary search tree

A = Treennode(1)
print(A)