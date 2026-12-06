class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        
        intervals = sorted(intervals, key=lambda x: x[0])   # O(nlogn)

        result = []

        for start, end in intervals:        # O(n)
            if not result or start > result[-1][1]:
                result.append([start, end])
                continue
            result[-1][1] = max(result[-1][1], end)    

        return result
