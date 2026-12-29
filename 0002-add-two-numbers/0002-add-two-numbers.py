# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        x=l1
        y=l2
        carry=0
        l3=ListNode()
        z=l3
        while x and y:
            s=x.val + y.val+carry
            carry=s//10
            s=s%10
            a=ListNode(s)
            z.next=a
            z=z.next
            x=x.next
            y=y.next
        while x:
            s=x.val + carry
            carry=s//10
            s=s%10
            a=ListNode(s)
            z.next=a
            z=z.next
            x=x.next
        while y:
            s=y.val + carry
            carry=s//10
            s=s%10
            a=ListNode(s)
            z.next=a
            z=z.next
            y=y.next
        if carry == 1:
            a=ListNode(1)
            z.next=a
        return l3.next