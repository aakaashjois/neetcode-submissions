class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        edges = dict()
        state = dict()

        for c in range(numCourses):
            edges[c] = []
            state[c] = 0

        for pre in prerequisites:
            edges[pre[0]].append(pre[1])
        
        def has_cycle(node):
            if state[node] == 1:
                return True
            if state[node] == 2:
                return False
            
            state[node] = 1
            for pre in edges[node]:
                if has_cycle(pre):
                    return True
            state[node] = 2
            return False
            
        for pre in prerequisites:
            if has_cycle(pre[0]):
                return False
        
        return True
        