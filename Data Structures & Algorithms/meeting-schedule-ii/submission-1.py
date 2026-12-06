"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        
        heap = []
        heapq.heapify(heap)

        intervals.sort(key=lambda x: x.start)

        r = 0

        for interval in intervals:
            if not heap:
                # Start the first meeting. Note down the end time.
                heapq.heappush(heap, interval.end)
                r = max(r, len(heap))
                continue
            
            while heap and interval.start >= heap[0]:
                # Meeting has ended before next meeting starts. Remove the reserved room.
                heapq.heappop(heap)
                r = max(r, len(heap))
            
            if not heap or interval.start <= heap[0]:
                # Reserve a new room
                heapq.heappush(heap, interval.end)
                r = max(r, len(heap))
        
        return r