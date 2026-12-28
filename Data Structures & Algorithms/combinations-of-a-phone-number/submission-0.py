class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if digits=='':
            return []
        res=[]
        subset=[]
        d1={2:'abc',3:'def',4:'ghi',5:'jkl',6:'mno',7:'pqrs',8:'tuv',9:'wxyz'}
        def dfs(idx):#idx=0
            #when to take photo
            if idx==len(digits):
                substr=''.join(subset)
                res.append(substr)
                return
            if idx>len(digits):
                return
            num=digits[idx]#num=3
           
            chars=d1[int(num)]#chars='def'
            for i in range(len(chars)):
                subset.append(chars[i])
                dfs(idx+1)
                subset.pop()
            pass
        dfs(0)
        return res

