# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    # time complexity: O(N)
    # space complexity: O(logN)
    def sortedArrayToBST(self, nums: list[int]) -> TreeNode | None:
        def dfs(start, end):
            if start > end:
                return None

            mid = (start + end)//2  # start <= end 
            return TreeNode(val=nums[mid], left=dfs(start, mid - 1), right=dfs(mid + 1, end))
            
        return dfs(0, len(nums) - 1)