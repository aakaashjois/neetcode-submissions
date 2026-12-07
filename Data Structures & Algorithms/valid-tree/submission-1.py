class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:

        # For n nodes, we need n-1 edges.
        if len(edges) != n - 1:
            return False
        
        adj = defaultdict(list)
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)

        visited = set()
        def dfs(node, parent):
            if node in visited:
                return False  # Cycle
            visited.add(node)
            for neighbor in adj[node]:
                if neighbor == parent:
                    # Handle the undirected part
                    continue
                if not dfs(neighbor, node):
                    return False
            return True
            
        return dfs(0, -1) and len(visited) == n