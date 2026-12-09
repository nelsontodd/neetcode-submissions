# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head is None or head.next is None:
            return head
        
        nh = head
        if head.next is not None:
            nh = self.reverseList(head.next) #overwrite our answer for the new head
            head.next.next = head # repoint the next elem in the list
        head.next = None
        return nh