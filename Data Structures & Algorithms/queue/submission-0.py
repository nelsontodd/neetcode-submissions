class Node:
    def __init__(self, value):
        self.value = value
        self.next = None
        self.prev = None

class Deque:
    
    def __init__(self):
        self.right = None
        self.left = None

    def isEmpty(self) -> bool:
        if self.right is None:
            return True
        return False

    def append(self, value: int) -> None:
        if self.right is None:
            self.right = self.left = Node(value)
            return
        else:
            nn = Node(value)
            self.right.next = nn
            nn.prev = self.right
            self.right = self.right.next

    def appendleft(self, value: int) -> None:
        if self.left is None:
            self.left = self.right = Node(value)
            return
        else:
            nn = Node(value)
            self.left.prev = nn
            nn.next = self.left
            self.left = self.left.prev

    def pop(self) -> int:
        if self.right is self.left:
            popped = self.right
            self.right = None
            self.left = None
        else:
            popped = self.right
            self.right = self.left
            if self.left.prev:
                self.left = self.left.prev
            self.right.next = None
        if popped is None:
            return -1
        return popped.value
            

    def popleft(self) -> int:
        if self.left is self.right:
            popped = self.right
            self.right = None
            self.left = None
        else:
            popped = self.left
            self.left = self.right
            if self.right.next:
                self.right = self.right.next
            self.left.prev = None
        if popped is None:
            return -1
        return popped.value
