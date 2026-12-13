# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    # Top-Down Iterative Approach (Morris)
    # time complexity: O(N)
    # space complexity: O(1)
    def flatten(self, root: TreeNode | None) -> None:
        """
        Do not return anything, modify root in-place instead.
        """
    
        while root:
            if root.left:
                left_rightmost = root.left
                while left_rightmost.right:
                    left_rightmost = left_rightmost.right
                left_rightmost.right = root.right
                root.right = root.left
                root.left = None
            root = root.right
