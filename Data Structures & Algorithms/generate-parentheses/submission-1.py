class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res=[]
        subset=[]
        left,right=0,0
        def dfs(left,right):
            if right==n and left==n:
                substr=''.join(subset)
                res.append(substr)
                return
            if left<n:
                subset.append('(')
                dfs(left+1,right)
                subset.pop()
            if right<left:
                subset.append(')')
                dfs(left,right+1)
                subset.pop()
            pass
        dfs(0,0)
        return res