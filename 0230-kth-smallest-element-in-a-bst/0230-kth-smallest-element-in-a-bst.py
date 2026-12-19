# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
import heapq
class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        h=[]
        stack=[]
        stack.append(root)
        while stack:
            x=stack.pop()
            heapq.heappush(h,-x.val)
            if len(h) > k:
                heapq.heappop(h)
            if x.left :
                stack.append(x.left)
            if x.right:
                stack.append(x.right)
        return -heapq.heappop(h)