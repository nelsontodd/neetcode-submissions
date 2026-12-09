# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if list1 is None:
            return list2
        if list2 is None:
            return list1

        sortedHeads = sorted({list1: list1.val, list2: list2.val}.items(), key=lambda item: item[1])
        mergedHead = sortedHeads[0][0]
        
        cur = mergedHead
        curn = mergedHead.next
        other = sortedHeads[1][0]
        print(f"cur: {cur.val}, curn: {curn.val}, other: {other.val}")
        while curn is not None:
            sortedOptions = sorted({curn: curn.val, other: other.val}.items(), key=lambda item: item[1])
            cur.next = sortedOptions[0][0]
            cur = cur.next
            curn = sortedOptions[0][0].next
            other = sortedOptions[1][0]
        if other is not None:
            cur.next = other
        
        return mergedHead
            