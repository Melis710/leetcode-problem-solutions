# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    # Hashmap + DFS (post order) 
    # time complexity: O(N)
    # space complexity: O(N)
    def findFrequentTreeSum(self, root: TreeNode | None) -> list[int]:
        
        hashmap = dict()

        def dfs(root):  # post order
            if root is None:
                return 0
            left_gain = dfs(root.left)
            right_gain = dfs(root.right)
            subtree_sum = left_gain + right_gain + root.val
            hashmap[subtree_sum] = hashmap.get(subtree_sum, 0) + 1
            return subtree_sum
        
        dfs(root)
        ## Two Pass instead of Sorting
        # find the max freq
        max_freq = max(hashmap.values())
        # find all subtree_sums with that max freq
        return [subtree_sum for subtree_sum, freq in hashmap.items() if freq == max_freq]
