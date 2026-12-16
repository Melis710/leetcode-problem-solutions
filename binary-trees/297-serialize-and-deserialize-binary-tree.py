# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Codec:
    # time complexity: O(N)
    # space complexity: O(N)
    def serialize(self, root):
        """Encodes a tree to a single string.
        
        :type root: TreeNode
        :rtype: str
        """
        elements = []
        def dfs(node):
            if node is None:
                elements.append("N")
                return
            elements.append(str(node.val))
            dfs(node.left)
            dfs(node.right)
        
        dfs(root)
        return ",".join(elements)
        
    def deserialize(self, data):
        """Decodes your encoded data to tree.
        
        :type data: str
        :rtype: TreeNode
        """
        data = data.split(",")
        data_idx = 0

        def dfs() -> "TreeNode | None":
            nonlocal data_idx 
            if data[data_idx] == 'N':
                data_idx += 1
                return None
            node = TreeNode(int(data[data_idx]))
            data_idx += 1

            node.left = dfs()
            node.right = dfs()
            return node
        
        return dfs()


        

# Your Codec object will be instantiated and called as such:
# ser = Codec()
# deser = Codec()
# ans = deser.deserialize(ser.serialize(root))