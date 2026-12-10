class Solution:
    # time complexity: O(N)
    # space complexity: O(H)
    def isBalanced(self, root: TreeNode | None) -> bool:
        def dfs(root) -> tuple[int, bool]:
            if root is None:
                return (0, True)
            
            left_depth, left_balanced = dfs(root.left)
            if not left_balanced:  # early exit
                return (0, False)  # depth does not matter

            right_depth, right_balanced = dfs(root.right)
            is_balanced = right_balanced and abs(left_depth - right_depth) <= 1
            return (1 + max(left_depth, right_depth), is_balanced)
            
        _, is_balanced = dfs(root)
        return is_balanced

class Solution:
    ## Chain of Boolean evaluations, short circuiting
    # time complexity: O(N)
    # space complexity: O(H)
    def isBalanced(self, root: TreeNode | None) -> bool:
        is_balanced = True

        def dfs(root) -> int:
            nonlocal is_balanced
            if not root or not is_balanced:  # early exit, short circuiting
                return 0
            left_depth = dfs(root.left)
            right_depth = dfs(root.right)
            is_balanced = is_balanced and abs(left_depth - right_depth) <= 1  # short circuit
            return 1 + max(left_depth, right_depth)  # return current tree depth
        
        dfs(root)
        return is_balanced

class Solution:
    ## SENTINEL (-1) TRICK: return -1 indicating "unbalanced" 
    # time complexity: O(N)
    # space c
    def isBalanced(self, root: TreeNode | None) -> bool:
        
        def dfs(root) -> int:
            if not root:
                return 0

            left_depth = dfs(root.left)
            if left_depth == -1:  # early stop, echo back -1
                return -1
            
            right_depth = dfs(root.right)
            if right_depth == -1 or abs(left_depth - right_depth) > 1:  # if right subtree is unbalanced or tree rooted at the current node is unbalanced signal it by -1
                return -1
            
            return 1 + max(left_depth, right_depth)  # balanced, return depth
        
        return dfs(root) != -1

