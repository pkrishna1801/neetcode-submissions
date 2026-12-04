# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution:
    def prev_node(self, prev:None, curr: Optional[ListNode]):
        if not curr:
            return prev
        else:
            next_node = curr.next
            curr.next = prev
            # prev = curr
            # curr = next_node
        return self.prev_node(curr, next_node)  

         

    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        cur = head
        prev = None
        head = self.prev_node(prev,cur)
        return head


        