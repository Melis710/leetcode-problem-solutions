# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    # Post Order DFS Traversal
    # time complexity: O(N)
    # space complexity: O(H)
    def longestZigZag(self, root: TreeNode | None) -> int:
        max_len = 0

        def dfs(root) -> tuple[int, int]:  # left_zigzag_length, right_zigzag_length
            nonlocal max_len
            if root is None:
                return (-1, -1)  # to cancel in math
            if root.left is None and root.right is None:  # leaf
                return (0, 0)

            left_left, left_right = dfs(root.left)  # left subtree's left and right zigzag lengths 
            right_left, right_right = dfs(root.right) # right subtree's left and right zigzag lengths
            left_gain = 1 + left_right
            right_gain = 1 + right_left
            # update max
            max_len = max(max_len, left_gain, right_gain)
            # return left and right zigzag lengths for this root
            return (left_gain, right_gain)
            
        dfs(root)
        return max_len
