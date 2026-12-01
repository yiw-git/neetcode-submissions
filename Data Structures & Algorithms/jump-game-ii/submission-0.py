class Solution:
    def jump(self, nums: List[int]) -> int:
        
        min_steps=[float('inf')]*len(nums)
        #list to hold the min steps to reach the current cell
        min_steps[0]=0
        for i in range(len(nums)):
            if min_steps[i]>len(nums) or nums[i]==0:
                continue
            for j in range(1, nums[i]+1):
                if i+j>=len(nums):
                    break
                min_steps[i+j]=min(min_steps[i+j], min_steps[i]+1)
                
        return min_steps[-1]