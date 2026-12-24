# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> list[list[int]]:
        ans=[]

        def fun(node,arr,s):
            nonlocal ans
            arr.append(node.val)
            s+=node.val
            if s == targetSum and not node.left and not node.right:
                ans.append(arr[:])
            if node.left :
                fun(node.left,arr,s)
            if node.right:
                fun(node.right,arr,s)
            x=arr.pop()
            s-=x
        if root:
            fun(root,[],0)
        return ans