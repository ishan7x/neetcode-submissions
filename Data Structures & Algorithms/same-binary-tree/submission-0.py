# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:

    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:        
        que1 = deque()
        que2 = deque()

        que1.append(p)
        que2.append(q)

        while (que1 and que2):
            for _ in range(len(que1)):
                p1 = que1.popleft()
                q1 = que2.popleft()

                if p1 is None and q1 is None:
                    continue
                if p1 is None or q1 is None or p1.val != q1.val:
                    return False
                
                que1.append(p1.left)
                que2.append(q1.left)
                que1.append(p1.right)
                que2.append(q1.right)




        return True if (not que1 and not que2) else False


                    






        