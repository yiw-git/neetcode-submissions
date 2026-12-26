class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res=[]
        subset=[]
        def dfs(i,total):
            #给商品拍快照
            if total==target:
                res.append(subset.copy())
                return
            elif total>target:
                return
            if i>=len(nums):
                return 
            #total<target:
            subset.append(nums[i])
            dfs(i,total+nums[i])
            subset.pop()
            dfs(i+1,total)

            pass
        dfs(0,0)
        return res