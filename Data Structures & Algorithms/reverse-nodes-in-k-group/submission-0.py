# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        n = 0
        node = head
        while node:
            n+=1
            node = node.next
        
        dummy = ListNode(0,head)
        prev = dummy

        for _ in range(n//k):
            curr = prev.next
            for _ in range(k-1):
                temp = curr.next
                curr.next = temp.next
                temp.next = prev.next
                prev.next = temp
            prev = curr
        return dummy.next