# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    # Recursive DFS: find maximum depth first, then with dfs return sum of nodes visited at the maximum depth (which are leaves automatically)
    # time complexity: O(N)
    # space complexity: O(H)
    def deepestLeavesSum(self, root: TreeNode | None) -> int:
        def depth(node) -> int:
            if node is None:
                return 0
            return 1 + max(depth(node.left), depth(node.right))
        
        max_depth = depth(root)
        def dfs(node, depth) -> int:  # return the sum of leaves at the max depth
            if node is None:
                return 0
            if depth == max_depth:
                return node.val
            return dfs(node.left, depth + 1) + dfs(node.right, depth + 1)
        
        return dfs(root, 1)
            
from collections import deque
class Solution:
    # MOST EFFICIENT: BFS to save the last level and summing up only the values of nodes at the last level
    # time complexity: O(N)
    # space complexity: O(W)
    def deepestLeavesSum(self, root: TreeNode | None) -> int:
        queue = deque([root])
        while queue:
            last_level = queue  # save last level, updated as the levels continue
            queue = deque()  # brand new queue for the nodes of next level
            for node in last_level:
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
        return sum([node.val for node in last_level])  # sum of nodes at max depth (last level)