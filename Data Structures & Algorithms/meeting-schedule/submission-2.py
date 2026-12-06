"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:


        intervals.sort(key=lambda interval: interval.start)

        return all(
            current.start >= previous.end
            for previous, current in zip(intervals, intervals[1:])
        )
