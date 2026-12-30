# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def oddEvenList(self, head: ListNode | None) -> ListNode | None:
        if not head or not head.next:
            return head
        x=head
        y=head.next
        z=y
        while y and y.next:
            temp=y.next
            y.next=y.next.next
            x.next=temp
            x=x.next
            x.next=z
            y=y.next
        return head