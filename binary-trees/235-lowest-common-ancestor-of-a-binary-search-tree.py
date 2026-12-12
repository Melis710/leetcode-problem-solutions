class Solution:
    # Recursive BST: once a node satisfy condition being between min(p, q) and max(p, q), return that node
    # time complexity: O(H)
    # space complexity: O(H) recursive call stack
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        left_bound = min(p.val, q.val)
        right_bound = max(p.val, q.val)
    
        if right_bound < root.val:
            return self.lowestCommonAncestor(root.left, p, q)
        elif left_bound > root.val:
            return self.lowestCommonAncestor(root.right, p, q)
        return root  # left_bound <= root.val <= right_bound 

class Solution:
    # Iterative BST, same logic as above
    # time complexity: O(H)
    # space complexity: O(1)
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        left_boundary, right_boundary = min(p.val, q.val), max(p.val, q.val)
        while root:
            if right_boundary < root.val:
                root = root.left 
            elif left_boundary > root.val:
                root = root.right
            else:  # left_boundary <= root.val <= right_boundary  (leave complex expressions like this to else clause)
                return root
