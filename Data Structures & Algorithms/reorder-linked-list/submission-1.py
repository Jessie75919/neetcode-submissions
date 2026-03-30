# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        
        # [0, n-1, 1, n-2, 2, n-3, 3, n-4, 4 ...]
        # [2 4 6 8 10 ] 5
        # [2 10 4 8 6]
        
        temp = []
        cur = head
        while cur:
            temp.append(cur)
            cur = cur.next
        
        l, r = 0, len(temp) - 1

        while l < r:
            temp[l].next = temp[r]
            
            if r - l > 0:
                temp[r].next = temp[l+1]
            r -= 1
            l += 1
            
            
        temp[l].next = None

