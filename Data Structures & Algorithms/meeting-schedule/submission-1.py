"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        if not intervals:
            return True
        intervals = sorted(intervals, key=lambda interval: interval.start)
        previous = intervals[0]

        for interval in intervals[1:]:
            if interval.start >= previous.end:
                previous = interval 
                continue
            else:
                return False
        return True