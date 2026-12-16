# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapPairs(self, head: ListNode | None) -> ListNode | None:

        dummy = ListNode(None)
        dummy.next = head
        prev = dummy
         
        while prev.next and prev.next.next:
            first = prev.next
            second = prev.next.next
            nextnode = second.next

            second.next = first
            first.next = nextnode
            prev.next = second

            prev = first 

        return dummy.next



        """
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
        """
        

        