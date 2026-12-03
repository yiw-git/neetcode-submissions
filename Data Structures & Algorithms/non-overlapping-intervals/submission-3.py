class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda a:a[1])
        removed=0
        prev_end=float('-inf')

        for start, end in intervals:
            if start>=prev_end:
                #there is no interval
                prev_end=end
            else:
                removed+=1
        return removed