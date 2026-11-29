# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        placeholder = dummy

        while list1 and list2:
            if list1.val < list2.val:
                placeholder.next = list1
                list1 = list1.next
            else:
                placeholder.next = list2
                list2 = list2.next
            placeholder = placeholder.next
        
        if list1:
            placeholder.next = list1
        elif list2:
            placeholder.next = list2
        
        return dummy.next
