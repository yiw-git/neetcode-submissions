"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""
import heapq

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        rooms=[] #record end time
        intervals.sort(key=lambda a:a.start)

        for interval in intervals:
            start=interval.start
            end=interval.end
            
            if rooms and rooms[0]<=start:
                heapq.heappop(rooms)
            heapq.heappush(rooms,end)
        return len(rooms)
#time Onlogn and space On