class Node:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next

class MyLinkedList:

    def __init__(self):
        self.head = None

    def printself(self):
        cur = self.head
        ind=0
        while cur is not None:
            print(f"(ind: {ind}, val: {cur.val})")
            print()
            ind+=1
            cur = cur.next
        
    def getnode(self, index: int) -> int:

        if self.head is None or index < 0:
            return -1

        cur = self.head
        i=0
        while i < index and cur.next is not None:
            cur = cur.next
            i+=1
        if i == index:
            return cur
        else:
            return -1

    def get(self, index: int) -> int:

        if self.head is None or index < 1:
            return -1

        cur = self.head
        i=0
        while i < index and cur.next is not None:
            cur = cur.next
            i+=1
        if i == index:
            return cur.val
        else:
            return -1

    def addAtHead(self, val: int) -> None:

        if self.head is None:
            self.head = Node(val, next=None)
            return
        NewHead = Node(val, next=self.head)
        self.head = NewHead

    def addAtTail(self, val: int) -> None:
        NewTail = Node(val, next=None)
        cur = self.head
        while cur.next is not None:
            cur = cur.next
        cur.next = NewTail

    def addAtIndex(self, index: int, val: int) -> None:
        if index == 0:
            self.addAtHead(val)
            return
        prev = self.getnode(index-1)
        cur = self.getnode(index)
        if cur == -1 and prev == -1:
            return
        if prev != -1 and cur == -1:
            self.addAtTail(val)
            return 
        newcur = Node(val, next=cur)
        prev.next = newcur

    def deleteAtIndex(self, index: int) -> None:
        self.printself()
        if index == 0:
            self.head = self.head.next
            return
        prev = self.getnode(index-1)
        cur = self.getnode(index)
        if cur in [None,-1]:
            return
        prev.next = cur.next
        cur.next = None

# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)