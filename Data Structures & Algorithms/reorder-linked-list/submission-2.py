# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow, fast = head, head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        second_part = slow.next
        pre = slow.next = None
        while second_part:
            tmp = second_part.next
            second_part.next = pre
            pre = second_part
            second_part = tmp

        first, second = head, pre
        while second:
            tmp1 = first.next
            temp2 = second.next
            first.next = second
            second.next = tmp1
            first = tmp1
            second = temp2

        


        