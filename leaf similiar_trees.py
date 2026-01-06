class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
    


def leafSimilar(self, root1:TreeNode, root2:TreeNode) -> bool:
    stk1 = []
    stk2 = []

    def make_Stk(root, listt):
        if not root:
            return 0
        
        left = self.leafSimilar(root.left, listt)
        right = self.leafSimilar(root.right, listt)

        if not left and not right:
            stk1.append(root.val)

        return True
    
    make_Stk(root1, stk1)
    make_Stk(root2, stk2)

    return stk1 == stk2

    
    

