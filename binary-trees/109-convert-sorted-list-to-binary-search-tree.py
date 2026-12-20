# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    # Use Binary Search Tree (BST) Inorder Traversal property
    # time complexity: O(N)
    # space complexity: O(logN)
    def sortedListToBST(self, head: ListNode | None) -> TreeNode | None:
        if head is None:  
            return None
        # calculate the linked list length - O(N)
        n = 0
        curr = head
        while curr:
            n += 1
            curr = curr.next
        
        curr = head  # shared state across recursive calls to iterate through linked list
        def build_inorder(start, end) -> TreeNode | None:
            nonlocal curr
            # base case
            if start > end:
                return None
            
            # recursive case
            mid = (start + end)//2  # mid point represents the current node
            left_subtree = build_inorder(start, mid-1)  # build left subtree
            root = TreeNode(val=curr.val, left=left_subtree)  # create the root for this mid point
            curr = curr.next  # advance the linked list pointer
            root.right = build_inorder(mid+1, end)  # build the right subtree

            return root
        
        return build_inorder(0, n-1)
