# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    # classic solution that doesn't utilizes BST property, allocates a set of complements instead
    # time complexity: O(N)
    # space complexity: O(N)
    def findTarget(self, root: Optional[TreeNode], k: int) -> bool:
        stack = [root]
        complements = set()
        while stack:
            node = stack.pop()
            if node.val in complements:
                return True
            complements.add(k - node.val)
            if node.left:
                stack.append(node.left)
            if node.right:
                stack.append(node.right)
        return False

class Solution:
    # solution that DOES UTILIZE BST PROPERTY, two sum problem given sorted input
    # TWO POINTERS approach
    # time complexity: O(N)
    # space complexity:O(H)
    def findTarget(self, root: Optional[TreeNode], k: int) -> bool:
        forward_inorder = []
        backward_inorder = []
        
        def push(stack, node, is_forward):
            while node:
                stack.append(node)
                node = node.left if is_forward else node.right
        
        push(forward_inorder, root, True)
        push(backward_inorder, root, False)

        while forward_inorder[-1] is not backward_inorder[-1]:
            pair_sum = forward_inorder[-1].val + backward_inorder[-1].val
            if pair_sum == k:
                return True
            elif pair_sum > k:  # go left, backward inorder
                node = backward_inorder.pop()
                push(backward_inorder, node.left, False)
            else:
                node = forward_inorder.pop()
                push(forward_inorder, node.right, True)
        
        return False



