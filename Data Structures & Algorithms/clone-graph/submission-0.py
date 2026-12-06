"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return
        
        maps = dict()
        
        def dfs(node):
            if node not in maps:
                maps[node] = Node(node.val)
                maps[node].neighbors = [dfs(n) for n in node.neighbors]
            return maps[node]
        
        return dfs(node)
    