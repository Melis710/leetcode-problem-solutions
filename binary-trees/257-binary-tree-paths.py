class Solution:
    # Backtracking, DFS
    # time complexity: O(n)
    # space complexity: O(h), in the worst case O(n)
    def binaryTreePaths(self, root: TreeNode | None) -> list[str]:
        res = []

        def dfs(root, path) -> None:
            if root is None:  # BASE CASE
                return
            path.append(str(root.val))  # process the current node

            if root.left is None and root.right is None:
                res.append("->".join(path))  # if leaf, path is complete
            else:
                dfs(root.left, path)  # add left paths rooted in this node
                dfs(root.right, path)  # add right paths 
            path.pop()  # undo this node
                
        dfs(root, [])
        return res

        