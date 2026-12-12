class Solution:
    # similar to LC-530
    # WITHOUT SHARED STATE, PURE RETURN 
    # preorder dfs
    # time complexity: O(N)
    # space complexity: O(H)
    def isValidBST(self, root: TreeNode | None) -> bool:
        
        def dfs(node, low, high) -> bool:
            if node is None:
                return True
            
            return low < node.val < high and dfs(node.left, low, node.val) and dfs(node.right, node.val, high)
        
        return dfs(root, float("-inf"), float("inf"))

class Solution:
    # Recursive In Order DFS with shared state (nonlocal last_visited)
    # time complexity: O(N)
    # space complexity: O(H)
    def isValidBST(self, root: TreeNode | None) -> bool:
        last_visited = float("-inf")
        def inorder(node) -> bool:
            nonlocal last_visited
            if node is None:  # True by default
                return True
            if not inorder(node.left) or last_visited >= node.val:  # short circuit
                return False
            last_visited = node.val  # update last visited node's value (aka prev) 
            return inorder(node.right)
        return inorder(root)
            