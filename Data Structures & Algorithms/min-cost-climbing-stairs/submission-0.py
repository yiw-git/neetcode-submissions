class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        
        totals=[0]*(len(cost)+1)
        #cost = [1,2,3]
        #totals index 0,1,2,3
        totals[0]=0
        totals[1]=0
        
        for i in range(2, len(cost)+1):
            totals[i]=min(totals[i-2]+cost[i-2], totals[i-1]+cost[i-1])
           
        return totals[-1]


