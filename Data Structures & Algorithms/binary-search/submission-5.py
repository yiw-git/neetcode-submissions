class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left,right=0, len(nums)-1

        while left<=right:
            mid=right-left
            num=nums[mid]
            if num>target:
                right=mid-1
            elif num<target:
                left=mid+1
            else:
                return mid
        return -1