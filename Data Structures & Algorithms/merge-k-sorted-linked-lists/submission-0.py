# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution:    
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        tail = dummy
        while list1 and list2:
            if list1.val<list2.val:
                tail.next = list1
                list1 =list1.next
            else:
                tail.next = list2
                list2 =list2.next
            tail = tail.next
        if list1:
            tail.next = list1
        else:
            tail.next = list2

        return dummy.next

    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not lists:
            return None
        if len(lists) == 1:
            return lists[0]
        mid = len(lists)//2
        left = self.mergeKLists(lists[:mid])      # This returns a merged list
        right = self.mergeKLists(lists[mid:])     # This returns a merged list
        
        return self.mergeTwoLists(left, right)
            
            
                