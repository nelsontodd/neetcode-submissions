# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        rev = []
        cur = head.next
        rev.append(cur)
        while cur is not None:
            cur = cur.next
            rev.append(cur)
        return rev[::-1]
