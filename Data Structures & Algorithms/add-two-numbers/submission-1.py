# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        curr = dummy
        carry = 0
        #change to or?
        while l1 or l2: 
            new_val = carry
            if l1:
                new_val += l1.val
                carry += l1.val
                l1 = l1.next
            if l2:
                new_val += l2.val
                carry += l2.val             
                l2 = l2.next   

            new_val = new_val % 10
            carry = carry // 10

            curr.next = ListNode(val=new_val)
            curr = curr.next 

        if carry:
            curr.next = ListNode(val=carry)

        return dummy.next