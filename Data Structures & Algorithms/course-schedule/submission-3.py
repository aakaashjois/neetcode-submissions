class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        edges = dict()
        state = dict()  # 0 - unvisited, 1 - visiting, 2 - visited

        for c in range(numCourses):
            edges[c] = []
            state[c] = 0

        for course, prerequisite in prerequisites:
            edges[course].append(prerequisite)
        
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
            
        for course in range(numCourses):
            if has_cycle(course):
                return False
        
        return True
        