# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:

    NULL = "!!!"
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:

        serial = []

        def dfs(node):
            if not node:
                serial.append(self.NULL)
                return
            serial.append(str(node.val))
            dfs(node.left)
            dfs(node.right)
        
        dfs(root)
        return ",".join(serial)



    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        serial = iter(data.split(","))
        
        def dfs():
            val = next(serial)
            if val == self.NULL:
                return

            node = TreeNode(int(val))
            node.left = dfs()
            node.right = dfs()
            
            return node
        
        root = dfs()
        return root
