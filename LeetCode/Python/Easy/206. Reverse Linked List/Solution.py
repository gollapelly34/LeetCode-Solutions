# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        temp = head
        prev = None
        while(temp):
            next = temp.next
            temp.next = prev
            prev = temp
            temp = next
        return prev


        