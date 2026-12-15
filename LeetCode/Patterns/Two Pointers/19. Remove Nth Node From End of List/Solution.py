# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
# we just use dummy when we have one node 
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:

        c = self.count(head)
        pos = c-n
        if c == 1 and n==1:
            return None
        if pos==0:
            return head.next
        i = 0
        prev = None
        temp = head
        while i<pos and temp:
            prev = temp
            temp = temp.next
            i += 1
        prev.next = temp.next
        return head
    
    def count(self, head: ListNode | None) -> int:
        length = 0
        curr = head
        while curr:
            length += 1
            curr = curr.next
        return length


    







        """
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
        """

        

    



             



