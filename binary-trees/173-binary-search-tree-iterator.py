# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class BSTIterator:

    def __init__(self, root: TreeNode | None):
        self.stack = []
        self.pointer = root
        
    def next(self) -> int:
        while self.pointer:
            self.stack.append(self.pointer)
            self.pointer = self.pointer.left

        self.pointer = self.stack.pop()
        curr_val = self.pointer.val
        self.pointer = self.pointer.right
        return curr_val

    def hasNext(self) -> bool:
        return bool(self.pointer or self.stack)
    


# Your BSTIterator object will be instantiated and called as such:
# obj = BSTIterator(root)
# param_1 = obj.next()
# param_2 = obj.hasNext()