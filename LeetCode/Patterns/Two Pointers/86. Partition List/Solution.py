# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def partition(self, head: ListNode | None, x: int) -> ListNode | None:
        headA = ListNode(0)
        headB = ListNode(0)

        t1 =headA
        t2 = headB
        temp = head
        while temp is not None:
            if temp.val < x:
                t1.next = temp
                t1 = t1.next
            else:
                t2.next = temp
                t2 = t2.next
            temp = temp.next
        t2.next = None
        t1.next = headB.next
        return headA.next        