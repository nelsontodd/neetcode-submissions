import queue
class MyStack:

    def __init__(self):
        self.q1 = queue.Queue()
        self.q2 = queue.Queue()

    def push(self, x: int) -> None:
        self.q1.put(x)

    def pop(self) -> int:
        cnt = 0
        initq = self.q1.qsize()
        if initq == 1:
            return self.q1.get_nowait()
        while initq > 0:
            cnt +=1
            self.q2.put(self.q1.get_nowait())
            if cnt == initq-1:
                last = self.q1.get_nowait()
                break
        self.q1 = self.q2
        self.q2 = queue.Queue()
        return last


    def top(self) -> int:
        cnt = 0
        initq = self.q1.qsize()
        if initq == 1:
            last = self.q1.get_nowait()
            self.q1.put(last)
            return last
 
        while initq > 0:
            cnt +=1
            self.q2.put(self.q1.get_nowait())
            if cnt == initq-1:
                last = self.q1.get_nowait()
                self.q2.put(last)
                break
        self.q1 = self.q2
        self.q2 = queue.Queue()
        return last


    def empty(self) -> bool:
        return self.q1.qsize() == 0


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()