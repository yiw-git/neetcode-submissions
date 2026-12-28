class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res=[]
        subset=[]
        def palindrome(s1):
            L=len(s1)
            if L==1:
                return True
            left=0
            right=L-1
            while left<=right and right>0 and left<L:
                if s1[left]==s1[right]:
                    left+=1
                    right-=1
                else:
                    return False
            return True

        def dfs(idx):#what is input, only idx??
            #when to take photo: idx==len-1
            if idx==len(s):
                res.append(subset.copy())
            incre=1
            while idx+incre<=len(s):
                if palindrome(s[idx:idx+incre]):
                    subset.append(s[idx:idx+incre])
                    dfs(idx+incre)
                    subset.pop()
                incre+=1
            pass
        dfs(0)
        return res
