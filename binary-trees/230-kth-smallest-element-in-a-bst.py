# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    # Utilize BST feature: Inorder DFS gives you elements "in order" 
    # left -> root -> right
    # time complexity: O(H + k)
    # space complexity: O(H)
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        kth_smallest = None  # shared across inorder dfs recursive calls

        def inorderDFS(node):
            nonlocal kth_smallest, k
            if node is None:
                return 
            inorderDFS(node.left)  # explore left first
            if kth_smallest is not None:  # once found return
                return
            
            if k == 1:  # if k is 1, the smallest is the current node
                kth_smallest = node.val
            elif k > 1:
                k -= 1
                inorderDFS(node.right)  # still k > 1, explore right
            
        inorderDFS(root)
        return kth_smallest
