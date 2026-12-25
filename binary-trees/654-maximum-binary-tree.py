# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    # divide and conquer approach
    # time complexity: O(N^2) - if the input is sorted
    # space complexity: O(H)
    def constructMaximumBinaryTree(self, nums: list[int]) -> TreeNode | None:
        def construct(start, end):
            # BASE CASE
            if start > end:
                return None
            if start == end:
                return TreeNode(val=nums[start], left=None, right=None)
            # RECURSIVE CASE
            max_val = float("-inf")
            max_idx = -1
            for i in range(start, end+1): # end index inclusive
                if nums[i] > max_val:
                    max_val = nums[i]
                    max_idx = i
            root = TreeNode(val=max_val)
            root.left = construct(start, max_idx-1)
            root.right = construct(max_idx+1, end)
            return root
        
        return construct(0, len(nums)-1)

class Solution:
    # Monotonically Decreasing Stack solution
    # time complexity: O(N)
    # space complexity: O(N)
    def constructMaximumBinaryTree(self, nums: list[int]) -> TreeNode | None:
        stack = []
        for num in nums:
            curr = TreeNode(val=num)
            while stack and stack[-1].val < num:  # find next maximum on the left side 
                curr.left = stack.pop() # pop every smaller node off the right spine
            if stack:  # if maximum on the left side, current node is the max of right subtree
                stack[-1].right = curr
            stack.append(curr)
        return stack[0]

