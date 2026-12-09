class Url:
    def __init__(self, url, prev=None, next=None):
        self.url = url
        self.next = next
        self.prev=prev

class BrowserHistory:

    def __init__(self, homepage: str):
        self.homepage = Url(homepage)
        self.cur = self.homepage

    def visit(self, url: str) -> None:
        self.cur.next = Url(url, next=None, prev=self.cur)
        self.cur = self.cur.next

    def back(self, steps: int) -> str:
        cur = self.cur
        i = steps
        while cur.prev is not None and i > 0:
            cur = cur.prev
            i-=1;
        self.cur = cur
        return cur.url

    def forward(self, steps: int) -> str:
        cur = self.cur
        i = 0
        while cur.next is not None and i < steps:
            cur = cur.next
            i+=1;
        self.cur = cur
        return cur.url


# Your BrowserHistory object will be instantiated and called as such:
# obj = BrowserHistory(homepage)
# obj.visit(url)
# param_2 = obj.back(steps)
# param_3 = obj.forward(steps)