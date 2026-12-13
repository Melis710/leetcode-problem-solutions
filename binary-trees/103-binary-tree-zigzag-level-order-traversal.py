# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    # BFS 
    # time complexity: 
    def zigzagLevelOrder(self, root: TreeNode | None) -> list[list[int]]:
        if root is None:
            return []
        res = []
        queue = deque([root])  # queue for BFS
        left2right = True
        while queue:
            n = len(queue)
            level = [0]*n  # allocate level list of size n
            for idx in range(n):
                popped = queue.popleft()
                if left2right:
                    level[idx] = popped.val
                else:  # from right to left
                    level[n-1-idx] = popped.val  # insert in reverse order

                if popped.left:
                    queue.append(popped.left)
                if popped.right:
                    queue.append(popped.right)
            res.append(level)
            left2right = not left2right  # alternate
        return res
                

                