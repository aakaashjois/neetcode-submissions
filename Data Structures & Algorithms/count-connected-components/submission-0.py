class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        
        adj = defaultdict(list)
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)
        
        def dfs(node, parent, visited):
            if node in visited:
                return
            visited.add(node)
            for neighbor in adj[node]:
                if neighbor == parent:
                    continue
                dfs(neighbor, node, visited)
        
        unvisited = set(range(n))
        count = 0
        while unvisited:
            visited = set()
            dfs(next(iter(unvisited)), -1, visited)
            count += 1
            unvisited -= visited
        
        return count