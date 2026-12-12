from collections import deque
class Solution:
    # BFS 
    # time complexity: O(N)
    # space complexity: O(W)
    def goodNodes(self, root: TreeNode) -> int:
        queue = deque([(root, float("-inf"))])
        count = 0
        while queue:
            node, max_val = queue.popleft()
            if node.val >= max_val:
                count += 1
            if node.left:
                queue.append((node.left, max(max_val, node.val)))
            if node.right:
                queue.append((node.right, max(max_val, node.val)))
        return count

class Solution:
    # Preorder Recursive DFS (same would be achieved using stack data structure iteratively)
    # time complexity: O(N)
    # space complexity: O(H)
    def goodNodes(self, root: TreeNode) -> int:
        
        def dfs(node, max_val) -> int:
            if not node:
                return 0
            count = 0
            if node.val >= max_val:
                max_val = node.val
                count = 1
            return count + dfs(node.left, max_val) + dfs(node.right, max_val)

        return dfs(root, float("-inf"))