class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        start, end=newInterval
        res=[]
        i=0
        n=len(intervals)
        while i<n and intervals[i][1]<start:
            res.append(intervals[i])
            i+=1
        #now interval end>start, so start must in the old interval
        while i<n and intervals[i][0]<=end:
            start=min(intervals[i][0], start)
            end=max(intervals[i][1], end)
            i+=1
        res.append([start, end])

        while i<n:
            res.append(intervals[i])
            i+=1

        return res
