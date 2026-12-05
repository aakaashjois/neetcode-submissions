# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        
        ms = float('-inf')
        
        def gain(node):
            
            nonlocal ms

            if not node:
                return 0
            
            left_gain = max(0, gain(node.left))
            right_gain = max(0, gain(node.right))
            node_gain = node.val + left_gain + right_gain

            if node_gain > ms:
                ms = node_gain
            
            return node.val + max(left_gain, right_gain)
        
        gain(root)
        return ms