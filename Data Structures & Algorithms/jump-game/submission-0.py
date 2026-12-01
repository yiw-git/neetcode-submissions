class Solution:
    def canJump(self, nums: List[int]) -> bool:
        if 0 not in nums:
            return True
        ls=[False]*len(nums)
        ls[0]=True
        for i in range(len(nums)):
            if ls[i]==False:
                continue
            for j in range(1,nums[i]+1):
                if i+j>=len(nums):
                    break
                ls[i+j]=True
        return ls[-1]

            