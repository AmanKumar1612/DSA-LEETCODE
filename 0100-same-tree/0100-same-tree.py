# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        if p is None and q is None:
            return True
        if p is None or q is None:
            return False
        if p.val != q.val:
            return False
        s1=[p]
        s2=[q]
        while s1 and s2:
            x=s1.pop(0)
            y=s2.pop(0)
            print(x,y)
            if x.left and y.left and x.left.val == y.left.val:
                s1.append(x.left)
                s2.append(y.left)
            elif x.left is None and y.left is None:
                pass
            else:
                return False
            if x.right and y.right and x.right.val == y.right.val:
                s1.append(x.right)
                s2.append(y.right)
            elif x.right is None and y.right is None:
                pass
            else:
                return False
        return True