# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow, fast = head, head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        middle = slow
        prev = None
        while slow:
            next_node = slow.next 
            slow.next = prev
            prev = slow
            slow = next_node
        #prev now contains last node
        half1, half2 = head, prev
        dummy = ListNode()
        curr = dummy 
        print(half1.val, half2.val, prev.val, curr.val, middle.val)
        while half1 != middle:
            print(True)
            curr.next = half1
            half1 = half1.next
            curr = curr.next 

            curr.next = half2
            half2 = half2.next
            curr = curr.next

