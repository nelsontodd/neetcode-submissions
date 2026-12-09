# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head is None or head.next is None:
            return head
        
        cur = head
        _next = head.next
        cur.next = None
        while _next is not None:
            nn = _next.next
            _next.next = cur
            cur = _next
            _next = nn

        return cur