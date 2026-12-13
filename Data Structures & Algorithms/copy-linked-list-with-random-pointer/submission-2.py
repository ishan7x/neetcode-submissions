"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""
from collections import defaultdict
class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return None
        seenDic = defaultdict()
        cur = head
        while cur:
            node = Node(cur.val)
            seenDic[cur] = node
            cur = cur.next
        cur = head
        while cur:
            if cur.next:
                seenDic[cur].next = seenDic[cur.next]
            if cur.random:
                seenDic[cur].random = seenDic[cur.random]

            cur = cur.next
        return seenDic[head]

        