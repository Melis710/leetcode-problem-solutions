# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    # BFS - Lever Order Traversal
    # time complexity: O(N)
    # space complexity: O(N)
    def averageOfLevels(self, root: TreeNode | None) -> list[float]:
        if not root:
            return []
        
        queue = deque([root])
        avgs = []
        while queue:
            total = 0
            n = len(queue)
            for _ in range(n):
                node = queue.popleft()
                total += node.val

                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)       
            avgs.append(total/n)
        
        return avgs
        
