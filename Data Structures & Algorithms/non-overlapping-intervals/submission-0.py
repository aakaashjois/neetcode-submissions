class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals = sorted(intervals, key=lambda x: x[0])       # nlogn

        ps, pe = intervals[0]
        counter = 0
        for start, end in intervals[1:]:
            if start >= pe:
                ps, pe = start, end
                continue
            pe = min(pe, end)
            counter += 1
        return counter