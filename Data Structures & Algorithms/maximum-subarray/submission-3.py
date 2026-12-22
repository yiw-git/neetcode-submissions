class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        #two pointers
        #right pointr move when withini the range
        #left pointer move when subarray sum is <=0
        if len(nums)==1:
            return nums[0]
        l=r=0
        
        max_sum=float('-inf')

        while l<=r and l<len(nums) and r<len(nums):
            if l==r:
                cur_sum=nums[l]
                max_sum=max(max_sum, cur_sum)
                
            else:
                cur_sum+=nums[r]
                max_sum=max(max_sum, cur_sum)
            if cur_sum<=0:
                r+=1
                l=r
                cur_sum=float('-inf')
            else:
                r+=1
        return max_sum

#time complexity is O(n)
#space complexity is O(1)

