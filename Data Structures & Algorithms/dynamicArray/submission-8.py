class DynamicArray:
    
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.Array = list(map(lambda x: 0, range(capacity)))
        self.size = 0

    def get(self, i: int) -> int:
        return self.Array[i]

    def set(self, i: int, n: int) -> None:
        self.Array[i] = n

    def pushback(self, n: int) -> None:
        #i = n
        #while i < len(self.Array):
        #    tmp = self.Array[i]
        #    self.Array[i] = self.Array[i+1]
        #    self.Array[i+1] = tmp
        if self.size == self.capacity:
            self.resize()
        self.Array[self.size] = n
        self.size +=1

    def popback(self) -> int:
        if self.size > 0:
            self.size -=1
        return self.Array[self.size]

    def resize(self) -> None:
        self.Array = [*self.Array, *list(map(lambda x: 0, range(self.capacity)))]
        self.capacity = 2*self.capacity

    def getSize(self) -> int:
        return self.size#len(list(filter(lambda x: x!=0, self.Array)))
    
    def getCapacity(self) -> int:
        return self.capacity
