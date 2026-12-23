# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    # recursive preorder traversal 
    # in-place 
    # time complexity: O(min(N, M))
    # space complexity: O(min(Hn, Hm))
    def mergeTrees(self, root1: TreeNode | None, root2: TreeNode | None) -> TreeNode | None:
        if root1 is None or root2 is None:
            return root1 or root2
        
        root1.val += root2.val
        root1.left = self.mergeTrees(root1.left, root2.left)
        root1.right = self.mergeTrees(root1.right, root2.right) 
        return root1

class Solution:
    # deep copy solution
    # time complexity: O(N+M)
    # space complexity: O(max(Hn, Hm))
    def mergeTrees(self, root1: TreeNode | None, root2: TreeNode | None) -> TreeNode | None:
        
        def preorder(root1, root2):
            if root1 is None and root2 is None:
                return None

            new_root = TreeNode()
            new_root.val = root1.val if root1 else 0
            new_root.val += root2.val if root2 else 0
            
            new_root.left = preorder(root1.left if root1 else None, root2.left if root2 else None)
            new_root.right = preorder(root1.right if root1 else None, root2.right if root2 else None)
            return new_root
    
        return preorder(root1, root2)
        
