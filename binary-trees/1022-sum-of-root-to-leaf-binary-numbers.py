# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    # preorder recursive dfs
    # time complexity: O(N)
    # space complexity: O(H)
    def sumRootToLeaf(self, root: TreeNode | None) -> int:
        
        def dfs(node, curr) -> int:
            if node is None:
                return 0
            curr = (curr << 1) + node.val  # 1 bit shift + current value (1 or zero)
            if node.left is None and node.right is None:
                return curr
            return dfs(node.left, curr) + dfs(node.right, curr)
        
        return dfs(root, 0)
        