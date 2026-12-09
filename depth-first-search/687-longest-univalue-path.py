# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    # Post Order DFS Traversal
    # time complexity: O(N)
    # space complexity: O(H) where H: height of tree. in worst case H=N
    def longestUnivaluePath(self, root: TreeNode | None) -> int:
        max_length = 0

        def dfs(root) -> int:
            nonlocal max_length
            if not root:
                return 0
            # DFS (always measure left and right lengths but only consider them if they are equal to the root)
            left_len = dfs(root.left)
            right_len = dfs(root.right)
            left_gain = left_len + 1 if root.left and root.left.val == root.val else 0
            right_gain = right_len + 1 if root.right and root.right.val == root.val else 0
            # update max_length
            max_length = max(max_length, left_gain + right_gain)
            # return maximum of left and right gains up the tree (as partial solution of another one)
            return max(left_gain, right_gain)

        dfs(root)
        return max_length