from collections import deque
class Solution:
    # BFS level by level explicitly, enqueuing nodes from right to left
    # append the first node of each level (which is the rightmost node of each level since added from right to left)
    # time complexity: O(N)
    # space complexity: O(N)
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        if root is None:
            return []

        queue = deque([root])
        res = []  # rightmost values at each level

        while queue:
            res.append(queue[0].val)  # append rightmost value of current level

            for _ in range(len(queue)): 
                node = queue.popleft()  # dequeue this level
                # enqueue new level from right to left nodes
                if node.right:
                    queue.append(node.right)
                if node.left:
                    queue.append(node.left)
        
        return res

class Solution:
    # Recursive Preorder (root -> right -> left) right-before-left DFS
    # time complexity: O(N)
    # space complexity: O(H)
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        res = []
        
        def dfs(node, depth) -> None:
            if node is None:
                return 
            if depth == len(res):
                res.append(node.val)
            dfs(node.right, depth + 1)
            dfs(node.left, depth + 1)
            
        dfs(root, 0)
        return res

class Solution:
    # Standard Recursive Preorder DFS 
    # left-before-right
    # IDEA: traverse left before right but override value in the list at revisited depth
    # since right subtrees will be visited later, the values in the resulting list will belong to the rightmost nodes at every depth (depth is index of our list here)
    
    # time complexity: O(N)
    # space complexity: O(H)
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        right_at_depth = []
        
        def dfs(node, depth) -> None:
            if node is None:
                return 

            if len(right_at_depth) == depth:  # new right side value to add at new depth, depth is our index
                right_at_depth.append(node.val)  # expand the list with new element
            else:  # depth < len
                right_at_depth[depth] = node.val  # override with the current node value (eventually rightmost node)

            dfs(node.left, depth + 1)
            dfs(node.right, depth + 1)  # since right subtree is visited later, updated values will be of rightmost side
            
        dfs(root, 0)
        return right_at_depth