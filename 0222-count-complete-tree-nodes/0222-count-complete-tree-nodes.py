# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def countNodes(self, root: TreeNode | None) -> int:
        if not root:
            return 0
        l=0
        r=0
        x=root
        while x:
            l+=1
            x=x.left
        x=root
        while x:
            r+=1
            x=x.right
        if l == r:
            return (2**l) - 1
        x=root
        while x:
            return 1+self.countNodes(x.left)+self.countNodes(x.right)