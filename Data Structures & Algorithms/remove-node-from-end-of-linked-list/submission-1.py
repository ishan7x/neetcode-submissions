# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        fast = head
        while n:
            fast = fast.next
            n-=1
        cur = head
        prev = None
        while fast:
            print(fast.val,cur.val)
            prev = cur
            cur = cur.next
            fast = fast.next
        if prev:
            prev.next = cur.next
        else:
            head = head.next
        return head

        