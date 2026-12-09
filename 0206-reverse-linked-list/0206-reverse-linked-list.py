# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        start=ListNode()
        x=head
        while x:
            n=ListNode(x.val,start.next)
            start.next=n

            x=x.next
        return start.next