# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    # time complexity: O(N)
    # space complexity: O(logN)
    def countDominantNodes(self, root: TreeNode | None) -> int:
        if root is None:
            return 0

        count_dominants = 0
        def dfs(node) -> int:
            nonlocal count_dominants
            if node.left is None:  # if complete tree has not left subtree, then no right subtree also
                count_dominants += 1
                return node.val  # maximum is the node itself

            subtree_max = dfs(node.left)  # find left subtree max
            if node.right is not None:  # if there is right subtree too, find right subtree max and update overall (left&right) subtree max
                subtree_max = max(subtree_max, dfs(node.right))
            
            if node.val >= subtree_max:  # if node value greater than or equal to its overall subtree max
                count_dominants += 1  # increment number of dominant nodes
                return node.val  # return node value since it is the maximum of the subtree rooted at this node
            return subtree_max

        dfs(root)
        return count_dominants
