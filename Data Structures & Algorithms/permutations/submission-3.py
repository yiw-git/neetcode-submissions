class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res=[]
        subset=[]
        visited=[False]*len(nums)
        def dfs():
            if len(subset)==len(nums):
                res.append(subset.copy())
                return
            for i in range(len(nums)):
                if visited[i]:
                    continue
                subset.append(nums[i])
                visited[i]=True
                dfs()
                subset.pop()
                visited[i]=False
            pass
        dfs()
        return res
        