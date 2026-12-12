class Solution:
    # Recursive In Order DFS - Utilize inorder traversal of BST 
    # time complexity: O(N)
    # space complexity: O(H) - a skewed tree might cause recursion error, CHECK THE ITERATIVE SOLUTION BELOW
    def getMinimumDifference(self, root: Optional[TreeNode]) -> int:
        min_diff = float("inf")  # initialize minimum difference
        last_visited = float("-inf")  # makes min difference float("inf") at first

        def inorderDFS(node):
            nonlocal min_diff, last_visited  # shared states (shared across recursive calls)
            if node is None:
                return 
            ## Recursive Inorder DFS Traversal ##
            inorderDFS(node.left)  # explore left
            # process current node
            min_diff = min(min_diff, node.val - last_visited)
            last_visited = node.val
            inorderDFS(node.right)  # explore right

        inorderDFS(root)  # let the helper function find min_diff
        return min_diff

class Solution:
    # Iterative In Order DFS Traversal using stack data structure
    # time complexity: O(N)
    # space complexity: O(H) - on the heap rather than the Python call stack, so a skewed 10,000-node BST will never trigger RecursionError
    def getMinimumDifference(self, root: Optional[TreeNode]) -> int:
        stack = []
        curr = root
        last_visited = float("-inf")  # last visited value
        min_diff = float("inf")  # minimum difference to find

        while curr or stack:  # mimics recursive descent down .left
            while curr:
                stack.append(curr)
                curr = curr.left
            
            curr = stack.pop()  # current visit
            min_diff = min(min_diff, curr.val - last_visited)  # calculate and update diff
            last_visited = curr.val  # update last visited node's value 

            curr = curr.right  # shift focus to the right subtree
        
        return min_diff

class Solution:
    # Alternative Pure Return with NO shared states (nonlocal) 
    # calculate based on low and high bounds of each node
    # preorder dfs

    ## IDEA: Think of (low, high) as a shrinking number window that follows you as you walk down the tree. 
    # low is the closest smaller ancestor above you (the floor).
    # high is the closest larger ancestor above you (the ceiling).
    # You start at the root with no limits: (-inf, +inf). Every step down tightens one wall of the window:
    # Step left from node -> everything on the left must be smaller than node.val, so node.val becomes the new ceiling: (low, node.val).
    # Step right from node -> everything on the right must be larger than node.val, so node.val becomes the new floor: (node.val, high).
    # time complexity: O(N)
    # space complexity: O(H)
    def getMinimumDifference(self, root: Optional[TreeNode]) -> int:
        def dfs(node, low, high) -> float:
            if node is None:
                return float("inf")
            return min(node.val - low, high - node.val, dfs(node.left, low, node.val), dfs(node.right, node.val, high))

        return dfs(root, float("-inf"), float("inf"))
