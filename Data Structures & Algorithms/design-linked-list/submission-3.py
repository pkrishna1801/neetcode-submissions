class ListNode:
    def __init__(self, val=0, next=None, prev=None):
        self.val = val
        self.next = next
        self.prev = prev

class MyLinkedList:
    def __init__(self):
        self.head = ListNode(0)  # dummy head
        self.tail = ListNode(0)  # dummy tail
        self.head.next = self.tail
        self.tail.prev = self.head
        self.size = 0

    def get(self, index: int) -> int:
        if index >= self.size or index < 0:
            return -1
        curr = self.head
        for _ in range(index+1):
            curr = curr.next
        return curr.val

    def addAtHead(self, val: int) -> None:
        return self.addAtIndex(0, val)

    def addAtTail(self, val: int) -> None:
        return self.addAtIndex(self.size, val)

    def addAtIndex(self, index: int, val: int) -> None:
        if index > self.size or index < 0:
            return 
        curr = self.head
        for _ in range(index+1):
            curr = curr.next
        prev_node = curr.prev
        new_node= ListNode(val, curr, prev_node)
        prev_node.next = new_node
        curr.prev =new_node
        self.size += 1

        

    def deleteAtIndex(self, index: int) -> None:
        if index >= self.size or index < 0:
            return 
        curr = self.head
        for _ in range(index+1):
            curr = curr.next
        prev_node = curr.prev
        next_node = curr.next
        prev_node.next = next_node
        next_node.prev = prev_node
        self.size -= 1

# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)