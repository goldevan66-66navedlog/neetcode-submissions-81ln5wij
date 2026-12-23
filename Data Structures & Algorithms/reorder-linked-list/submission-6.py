# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        sentenial = ListNode()
        sentenial.next = head
        prev = head
        while(prev.next and prev.next.next):
            # reaching end of list
            if(head.next.next == None):
                temp = prev.next
                prev.next = head.next
                prev.next.next = temp
                head.next = None
                prev = prev.next.next
                head = prev
            head = head.next
        
