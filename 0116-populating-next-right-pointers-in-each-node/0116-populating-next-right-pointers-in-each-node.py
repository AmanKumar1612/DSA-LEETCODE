"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, left: 'Node' = None, right: 'Node' = None, next: 'Node' = None):
        self.val = val
        self.left = left
        self.right = right
        self.next = next
"""

class Solution:
    def connect(self, root: 'Optional[Node]') -> 'Optional[Node]':
        if not root:
            return None
        queue=[]
        queue.append(root)
        while queue:
            l=len(queue)
            x=queue.pop(0)
            if x.left:
                queue.append(x.left)
            if x.right:
                queue.append(x.right)
            for i in range(l-1):
                y=queue.pop(0)
                x.next=y
                x=y
                if x.left:
                    queue.append(x.left)
                if y.right:
                    queue.append(x.right)
            x.next=None
        return root