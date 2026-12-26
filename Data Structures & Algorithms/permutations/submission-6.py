class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res=[]
        subset=[]
        L=len(nums)
        visited=[False]*L
        def dfs():
            if len(subset)==L:
                res.append(subset.copy())
                return
            
            for j in range(L):
                if visited[j]:
                    continue
                subset.append(nums[j])
                visited[j]=True
                dfs()
                subset.pop()
                visited[j]=False

        dfs()
        return res


