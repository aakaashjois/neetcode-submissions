class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        
        intervals = sorted(intervals, key=lambda x: x[0])   # O(nlogn)

        result = [intervals[0]]

        for interval in intervals[1:]:
            if interval[0] > result[-1][1]:
                result.append(interval)
                continue
            if interval[1] <= result[-1][1]:
                continue
            if interval[1] >= result[-1][1]:
                result[-1][1] = max(result[-1][1], interval[1])

        return result
