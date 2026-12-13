class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        #try the minimum value-1, then try 2, the 3 
        #if 2 okay, then stop, the time needed less than h, then return
        left, right=1, max(piles)
        while left<right:
            mid=(left+right)//2
            time=0
            for pile in piles:
                time+=(pile+mid-1)//mid
            if time<=h:
                right=mid
            else:
                left=mid+1
        
        return left   


        





