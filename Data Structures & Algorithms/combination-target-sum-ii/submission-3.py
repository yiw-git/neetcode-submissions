class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        res=[]
        subset=[]

        def dfs(i,total):
            if total==target:
                res.append(subset.copy())
                return
            if total>target or i>=len(candidates):
                return
            subset.append(candidates[i])
            #starting from 0 and addend idx 0
            dfs(i+1,total+candidates[i])
            #input is idx 1 and total is idx 0
            subset.pop()#pop out idx 0
            while i+1<len(candidates) and candidates[i+1]==candidates[i]:
                i+=1
            dfs(i+1,total)#try idx 2 if idx 1 not work
            pass

        dfs(0,0)
        return res
        
        