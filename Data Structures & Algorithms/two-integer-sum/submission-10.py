class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dict1={}
        #key target for second, value the first value index

        for i, num in enumerate(nums):
            dict1[target-num]=i
        for j, num in enumerate(nums):
            if num in dict1:
                if j<dict1[num]:
                    return [j,dict1[num]]
                elif j>dict1[num]:
                    return [dict1[num],j]
#time is On, space On