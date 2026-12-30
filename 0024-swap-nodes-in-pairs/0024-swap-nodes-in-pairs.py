# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapPairs(self, head: ListNode | None) -> ListNode | None:
        if not head or not head.next:
            return head
        x=head
        y=head.next
        temp=x.next
        x.next=x.next.next
        temp.next=x
        while x and x.next and x.next.next:
            z=x
            x=x.next
            temp=x.next
            x.next=x.next.next
            temp.next=x
            z.next=temp
        return y