class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums)==0:
            return 0
        nums_set=set(nums)
        max_len=1
        for num in nums_set:
            #due to time complexity
            #i only consider the start of the substr
            if num-1 not in nums_set:
                current=num
                count=1
                while current+1 in nums_set:
                    current+=1
                    count+=1
                max_len=max(max_len, count)
           
        return max_len
        

