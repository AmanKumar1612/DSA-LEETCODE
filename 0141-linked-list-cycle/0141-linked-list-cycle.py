# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        x=head
        y=head
        while  y and y.next and y.next.next:
            x=x.next
            y=y.next.next
            if x == y:
                return True
            
        return False