# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def rotateRight(self, head, k):
        if head is None or head.next is None:
            return head

        temp = head
        count = 1

        while temp.next:
            count += 1
            temp = temp.next
            
        temp.next = head
        temp = head

        k = k % count
        pos = count - k

        if k == 0:
            return head

        for i in range(pos - 1):
            temp = temp.next

        head = temp.next
        temp.next = None

        return head






    
        