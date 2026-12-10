class Node:
    def __init__(self, key):
        self.next = None
        self.prev = None
        self.key = key
        

class LRUCache(object):

    def __init__(self, capacity):
        """
        :type capacity: int
        """
        self.capacity = capacity
        self.head = None
        self.tail = None
        self.valmap = {}
        self.nodmap = {}

    def get(self, key):
        """
        :type key: int
        :rtype: int
        """
        if key in self.valmap:
            #Theres a few cases.

            # Case 1) Self.tail = self.head. Nothing changes in this case
            if self.tail is self.head:
                return self.valmap[key]
            # Case 2) Length 2
            elif self.head.next is self.tail:
                # If we are accessing the head
                # Again nothing changes
                if self.head.key == key:
                    return self.valmap[key]
                
                # If we hit the tail we have to swap
                if self.tail.key == key:
                    temp = self.head
                    self.head = self.tail
                    self.head.next = temp
                    self.head.prev = None
                    self.tail = temp
                    self.tail.prev = self.head
                    self.tail.next = None
                    return self.valmap[key]
            else: # We are > len 2
                if self.nodmap[key] is self.tail:
                    self.tail.prev.next = None # This is the new tail
                    self.tail.next = self.head # Circle the tail back to the beginning
                    self.head.prev = self.tail
                    self.head = self.tail # Set the new head
                    self.tail = self.tail.prev # Set the new tail
                    self.head.prev = None
                    return self.valmap[key]
                elif self.nodmap[key] is self.head:
                    return self.valmap[key]
                else:
                    #If its just some random node
                    self.nodmap[key].prev.next = self.nodmap[key].next # Sever the connection
                    self.nodmap[key].next.prev = self.nodmap[key].prev
                    self.nodmap[key].next = self.head # Circle this elem back to beginning
                    self.head.prev = self.nodmap[key]
                    self.head = self.nodmap[key] # Set the new head
                    return self.valmap[key]
        return -1
    def put(self, key, value):
        """
        :type key: int
        :type value: int
        :rtype: None
        """

        # Also a few cases here
        
        # Case 1: We are empty
        if self.head == None:
            nn = Node(key)
            self.head = nn
            self.tail = nn
            self.valmap[key] = value
            self.nodmap[key] = nn
            return
        # Case 2: 1 elem
        if self.head is self.tail:
            # A few Sub cases
            # 1) This new node has the same key as our headtail:
            if key in self.valmap:
                self.valmap[key] = value
                return
            # 2) This new node is not in our map but we only have capacity 1
            elif self.capacity == 1:
                nn = Node(key)
                self.head = nn
                self.tail = nn
                self.valmap  = {key: value}
                self.nodmap[key] = nn
                return
            # 3) We have capacity > 1
            else:
                # This elem becomes the new head
                nn = Node(key)
                self.head = nn
                self.head.next = self.tail
                self.tail.prev = self.head
                self.tail.next = None
                self.head.prev = None
                self.valmap[key] = value
                self.nodmap[key] = nn
                return
        
        # Case 3: >1 elem and this key in our map
        if key in self.valmap:
            self.valmap[key] = value
            #This random elem becomes our new head
            # Maybe its already the head
            if self.nodmap[key] is self.head:
                # And thats it
                return
            if self.nodmap[key] is self.tail:
                self.tail = self.tail.prev # Set the new tail
                self.tail.next = None 
            else:
                self.nodmap[key].prev.next = self.nodmap[key].next # Unlink from the middle
                self.nodmap[key].next.prev = self.nodmap[key].prev
            self.nodmap[key].next = self.head
            self.head.prev = self.nodmap[key]
            self.head = self.nodmap[key]
            return
        
        # Case 4: > 1 elem but 
        if len(self.valmap) == self.capacity:
            # Have to delete the tail
            self.valmap.pop(self.tail.key)
            self.nodmap.pop(self.tail.key)
            self.tail = self.tail.prev
            self.tail.next = None
        # Handled all the other cases so were done 
        nn = Node(key)
        self.valmap[key] = value
        self.nodmap[key] = nn
        nn.next = self.head
        self.head.prev = nn
        self.head = nn

# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)