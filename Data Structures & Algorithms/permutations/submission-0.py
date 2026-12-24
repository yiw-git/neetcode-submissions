class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res=[]
        subset=[]
        L=len(nums)
        visited=[False]*len(nums)

        def dfs(i,visited):
            subset.append(nums[i])
            visited[i]=True
            print('test')
            if all(visited):
                print(11)
                res.append(subset.copy())
               #return
            
            for j in range(L):
                if visited[j]==False:
                    dfs(j,visited)
            subset.pop()
            visited[i]=False


            
        for i in range(L): #i is index
            dfs(i,visited)

        return res