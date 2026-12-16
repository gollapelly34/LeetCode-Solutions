# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapPairs(self, head: ListNode | None) -> ListNode | None:
        if head is None or head.next is None:
            return head
        prev = None
        curr = head

        while curr and curr.next:
            first = curr
            second = curr.next

            first.next = second.next
            second.next = first

            if prev is not None:
                prev.next = second
            else:
                head = second
            
            prev = first
            curr = first.next

        return head
        

        