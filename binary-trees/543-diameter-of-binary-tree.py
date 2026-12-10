# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    # Post Order DFS
    # time complexity: O(N)
    # space complexity: O(H)
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        max_len = 0

        def dfs(node) -> int:  # post order dfs
            nonlocal max_len
            if node is None:
                return 0
            
            left_len = dfs(node.left)  # 0 for leaf
            right_len = dfs(node.right)  # 0 for leaf
            
            max_len = max(max_len, left_len + right_len) # 0 for leaf
            return 1 + max(left_len, right_len)  # return (1 + 0) from a leaf to subtree root
        
        dfs(root)
        return max_len
            
