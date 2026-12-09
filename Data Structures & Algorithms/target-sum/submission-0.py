class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        n=len(nums)
        total=sum(abs(num) for num in nums)

        if abs(target)>total:
            return 0
        #dp[i][s+total]
        #use the first i number, cell is the total solutions
        dp=[[0]*(2*total+1) for _ in range(n+1)]

        #do not use any num but 1 solution to get 0
        dp[0][total]=1 #index total means sum 0

        for i, num in enumerate(nums):
            for s in range(-total, total+1):
                ways=dp[i][s+total]
                if ways==0:
                    continue
                dp[i+1][s+num+total]+=ways
                dp[i+1][s-num+total]+=ways

                
            
        return dp[n][target+total]

