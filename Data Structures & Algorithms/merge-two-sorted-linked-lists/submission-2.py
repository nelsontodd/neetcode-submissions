# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:

        cur = list1
        cur2 = list2
        if cur is None:
            return cur2
        if cur2 is None:
            return cur
        itr = None
        if cur.val < cur2.val:
            itr = cur
            cur = cur.next
        elif cur2.val < cur.val:
            itr = cur2
            cur2 = cur2.next
        else:
            itr = cur
            cur = cur.next
        
        if cur is None:
            itr2 = cur2
            cur2 = cur2.next
        elif cur2 is None:
            itr2 = cur
            cur = cur.next
        elif cur.val < cur2.val:
            itr2 = cur
            cur = cur.next
        elif cur2.val < cur.val:
            itr2 = cur2
            cur2 = cur2.next
        else:
            itr2 = cur
            cur = cur.next
        
        itr.next = itr2
        print(itr.val)
        print(itr2.val)
        print(cur)
        print(cur2)
        while cur is not None or cur2 is not None:
            if cur is None:
                itr2.next = cur2
                itr2 = cur2
                cur2 = cur2.next
            elif cur2 is None:
                itr2.next = cur
                itr2 = cur
                cur = cur.next
            else:
                if cur.val < cur2.val:
                    itr2.next = cur
                    itr2 = cur
                    cur = cur.next
                elif cur2.val < cur.val:
                    itr2.next = cur2
                    itr2 = cur2
                    cur2 = cur2.next
                else:
                    itr2.next = cur
                    itr2 = cur
                    cur = cur.next

            print(itr2.val)
            if itr2.val == 4:
                print(cur)
                print(cur2)

        itr2.next = None
        return itr
        