# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    # same as LC-105, only difference being right-before-left due to post order
    # time complexity: O(N)
    # space complexity: O(N)
    def buildTree(self, inorder: list[int], postorder: list[int]) -> TreeNode | None:
        inorder_index_map = {val: idx for idx, val in enumerate(inorder)}
        n = len(postorder) - 1
        next_root_idx = n 

        def dfs(start, end):
            nonlocal next_root_idx
            if start > end:
                return None

            root_val = postorder[next_root_idx]
            next_root_idx -= 1
            root_idx = inorder_index_map[root_val]

            right_subtree = dfs(root_idx + 1, end)
            left_subtree = dfs(start, root_idx - 1)
            return TreeNode(val=root_val, left=left_subtree, right=right_subtree)

        return dfs(0, n)
    