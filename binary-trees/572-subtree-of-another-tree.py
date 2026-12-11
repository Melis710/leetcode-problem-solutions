# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    ## OUTER RECURSION: to traverse (preorder dfs) the tree of root 
    ## INNER RECURSION: to check subtree equivalence (leetcode - 100, preorder dfs) at the current visited node
    # time complexity: O(N*M)
    # space complexity: O(Hroot)
    def isSubtree(self, root: TreeNode | None, subRoot: TreeNode | None) -> bool:
        if not root:
            return False
        
        def isSame(p, q) -> bool:
            # check structural equivalence
            if not p or not q: 
                return p is q 
            # check value equivalence and recursively check structural and value equivalence of left and right subtrees
            return p.val == q.val and isSame(p.left, q.left) and isSame(p.right, q.right)
        
        if isSame(root, subRoot):
            return True
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)
            