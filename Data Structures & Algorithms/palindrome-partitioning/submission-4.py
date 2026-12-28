class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res=[]
        subset=[]
        def pal(s1):
            return s1==s1[::-1]

        def dfs(idx):
            if idx==len(s):
                res.append(subset.copy())
                return
            for end in range(idx, len(s)):
                substr=s[idx:end+1]
                if not pal(substr):
                    continue
                else:
                    subset.append(substr)
                    dfs(end+1)
                    subset.pop()

            
            pass

        dfs(0)
        return res