class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        if not nums:
            return 0
        count=0
        for i in range(len(nums)):
            num=nums[i]
            if num==val:
                nums[i]=101
                count+=1
            else:
                continue
        nums.sort()
        return len(nums)-count
