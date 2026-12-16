# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        """
        Do not return anything, modify head in-place instead.
        """

        if not head:
            return
        l = []
        temp = head
        while temp:
            l.append(temp)
            temp = temp.next
        
        left = 0
        right = len(l) - 1
        while left < right:
            l[left].next = l[right]
            left += 1

            if left == right:
                break

            l[right].next = l[left]
            right -= 1

        l[left].next = None


















"""


        l1 = []
        temp = head
        l1.pop(0)
        while(l1):
            if front == 0:
                temp.next = l1.pop()
                temp = temp.next
                front = 1
            else:
                temp.next = l1.pop(0)
                temp = temp.next
                front = 0
        temp.next = None
        



         """   
  