# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    ## VERY LONG, BFS SOLUTION - NOT RECOMMENDED
    # IDEA: symmetry implies horizontal, level-by-level processing -> queue (BFS)
    # checking symmetry implies stack per level
    # time complexity: O(N)
    # space complexity: O(W) where W is the max width of the tree
    def isSymmetric(self, root: TreeNode | None) -> bool:
        if not root.left and not root.right:  # no child, symmetric by default
            return True
        
        queue = deque()
        # add left&right subtrees
        if root.left:  
            queue.append(root.left)
        if root.right:
            queue.append(root.right)
        
        while queue:
            n = len(queue)
            if n % 2: # n is odd, no structural symmetry
                return False
            
            half_size = n//2  # number of nodes in a level / 2
            stack = [None]*half_size  # values of half of the level
            for i in range(half_size):
                node = queue.popleft()
                stack[i] = node
                # add dequeued node's children
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)

            # compare with the other half
            for _ in range(half_size):
                node = queue.popleft()
                node_stack = stack.pop()
                if node_stack.val != node.val:  # check value symmetry
                    return False
                # check structural symmetry
                if (not node_stack.left or not node.right) and node_stack.left is not node.right:
                    return False
                if (not node_stack.right or not node.left) and node_stack.right is not node.left:
                    return False
                # add dequeued node's children
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
        
        return True

class Solution:
    # BFS
    # time complexity: O(N)
    # space complexity: O(W)
    def isSymmetric(self, root: TreeNode | None) -> bool:
        queue = deque([(root.left, root.right)])
        while queue:
            left, right = queue.popleft()
            # check structural symmetry
            if not left and not right:  # if both None, continue
                continue
            
            if not left or not right or left.val != right.val:  # check structural and value symmetry
                return False
            
            queue.append((left.left, right.right))
            queue.append((left.right, right.left))
            
        return True
            
class Solution:
    # Recursive Preorder DFS just like Leetcode 100, but with pointers swapped
    # time complexity: O(N)
    # space complexity: O(H)
    def isSymmetric(self, root: TreeNode | None) -> bool:
        
        def isMirror(p, q) -> bool:
            if not p or not q:
                return p is q
            return p.val == q.val and isMirror(p.left, q.right) and isMirror(p.right, q.left)  # swap pointers to check if is mirror

        return isMirror(root.left, root.right)

