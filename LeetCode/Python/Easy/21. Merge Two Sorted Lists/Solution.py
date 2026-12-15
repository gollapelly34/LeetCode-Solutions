# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:

        temp1 = list1
        temp2 = list2
        new_head = ListNode(0)
        curr = new_head

        if list1 == None and list2 == None:
            return None
        
        while temp1 and temp2:
            if temp1.val <= temp2.val:
                curr.next = temp1
                temp1 = temp1.next 
                curr = curr.next
            else:
                curr.next = temp2
                temp2 = temp2.next 
                curr = curr.next
        if temp1:
            curr.next = temp1
        else:
            curr.next = temp2

        return new_head.next
      
    

        

        

        


        
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    """
        dummy = ListNode()
    
        temp = dummy

        while list1 and list2:
            if list1.val <= list2.val:
                temp.next = list1
                list1 = list1.next
            else:
                temp.next = list2
                list2 = list2.next

            temp = temp.next

        if list1:
            temp.next = list1
        else:
            temp.next = list2

        return dummy.next
        """