# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    # Preorder DFS
    # time complexity: O(min(N, M))
    # space complexity: O(min(Hn, Hm))
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        if not p or not q:  # if both exist, skip
            return p is q  # one of them None or both of them None? if both are None, return True

        # both are not None
        return p.val == q.val and self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right) 