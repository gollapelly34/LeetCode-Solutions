# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: ListNode | None, left: int, right: int) -> ListNode | None:

        if head is None or head.next is None:
            return head
        
        if left == right:
            return head

        l = 0
        temp = head
        prefix = ListNode(None)

        while temp:
            l  += 1
            if l == left:
                break
            prefix = temp
            temp = temp.next

        dummy = temp
        rev = right - left
        prev = temp
        curr = temp.next

        i = 0

        while curr and i<rev:
            newnode = curr.next
            curr.next = prev
            prev = curr
            curr = newnode
            i += 1
        prefix.next = prev
        dummy.next = curr

        if left == 1:
            return prefix.next

        return head



    
        
        
            
        