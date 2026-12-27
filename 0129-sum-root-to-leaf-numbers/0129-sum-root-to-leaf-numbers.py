# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumNumbers(self, root: TreeNode | None) -> int:
        s=0

        def fun(node,no):
            nonlocal s
            if node.right is None and node.left is None:
                s+=no
                return
            if node.left:
                fun(node.left,no*10+node.left.val)
            if node.right:
                fun(node.right,no*10+node.right.val)
        if root is None:
            return 0
        fun(root,root.val)
        return s