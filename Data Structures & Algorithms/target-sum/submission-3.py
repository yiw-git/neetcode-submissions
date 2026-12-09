class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        n=len(nums)
        total=sum(abs(num) for num in nums)
        if total<abs(target):
            return 0
        dp=[[0]*(2*total+1) for _ in range(n+1)]

        dp[0][total]=1

        for idx, num in enumerate(nums):
            for cur_sum in range(-total, total+1):
                ways=dp[idx][cur_sum+total]

                if ways==0:
                    continue
                
                dp[idx+1][cur_sum+total+num]+=ways
                dp[idx+1][cur_sum+total-num]+=ways
        return dp[n][target+total]


