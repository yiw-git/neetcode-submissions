class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        nums=numbers
        n=len(nums)
        left, right=0, n-1
        while left<right and right>=0 and left<n:
            if nums[left]+nums[right]<target:
                left+=1
            elif nums[left]+nums[right]>target:
                right-=1
            else:
                print(left, right)
                return [left+1, right+1]



