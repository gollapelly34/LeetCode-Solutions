# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        dummy = ListNode(-1)
        dummy.next = head
        slow ,fast = dummy,dummy
        for i in range(n):
            fast = fast.next
        while(fast.next):
            slow = slow.next
            fast = fast.next
        slow.next = slow.next.next

        return dummy.next

    



             



