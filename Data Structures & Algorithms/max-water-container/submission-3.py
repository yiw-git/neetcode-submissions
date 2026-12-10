class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_water=0
        n=len(heights)
        p1,p2=0, n-1
        
        while p1<=p2:
            cur=min(heights[p1],heights[p2])*(p2-p1)
            max_water=max(max_water, cur)
            if heights[p1]<=heights[p2]:
                p1+=1
                while p1<n and heights[p1]<=heights[p1-1]:
                    p1+=1
            else:
                p2-=1
                while p2>0 and heights[p2]<=heights[p2+1]:
                    p2-=1
        return max_water



