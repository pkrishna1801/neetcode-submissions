class ListNode:
    def __init__(self, val, prev=None, next=None):
        self.val = val
        self.prev = prev
        self.next = next

class BrowserHistory:

    def __init__(self, homepage: str):
        self.head = ListNode(homepage)
        self.point = self.head
        self.head.next = self.point
        self.point.prev = self.head
        self.size = 1
        # self.point = self.tail

    def visit(self, url: str) -> None:
        new_node = ListNode(url)
        self.point.next= new_node
        new_node.prev = self.point
        self.point=new_node

    def back(self, steps: int) -> str:
        for _ in range(steps):
            if self.point.prev == None:
                break
            self.point =self.point.prev
        return self.point.val

    def forward(self, steps: int) -> str:
        for _ in range(steps):
            if self.point.next == None:
                break
            self.point =self.point.next
        return self.point.val
        


# Your BrowserHistory object will be instantiated and called as such:
# obj = BrowserHistory(homepage)
# obj.visit(url)
# param_2 = obj.back(steps)
# param_3 = obj.forward(steps)