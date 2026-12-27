class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res=[]
        substr=''
        left, right=0,0
        def dfs(left,right):
            nonlocal substr
            if right==n and left==n:
                res.append(substr)
                return
            if left<n:
                substr+='('
                dfs(left+1,right)
                substr=substr[:-1]
            if right<left:
                substr+=')'
                dfs(left,right+1)
                substr=substr[:-1]
            pass
        dfs(left,right)
        return res

