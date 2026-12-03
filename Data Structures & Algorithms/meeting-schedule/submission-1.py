"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        intervals.sort(key=lambda a:a.start)
        prev_end=-1

        for interval in intervals:
            start=interval.start
            end=interval.end
            if prev_end==-1:
                prev_end=end
            else:
                if start<prev_end:
                    return False
                else:
                    prev_end=end
        return True
