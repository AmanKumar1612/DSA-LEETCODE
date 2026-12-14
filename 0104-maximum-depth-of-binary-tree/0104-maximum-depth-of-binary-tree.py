# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        if not root:
            return 0
        x=root
        stack=[x]
        c=0
        while stack:
            c+=1
            l=len(stack)
            for i in range(l):
                y=stack.pop(0)
                if y.left is not None:
                    stack.append(y.left)
                if y.right is not None:
                    stack.append(y.right)
        return c
