class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        
        if len(strs)==0:
            return ''
        if len(strs)==1:
            return strs[0]

        word1=strs[0]
      
        for i in range(1,len(strs)):
            word2=strs[i]
            length=min(len(word1), len(word2))
            res=''
            for j in range(length):
                if word1[j]==word2[j]:
                    res+=word1[j]
                else:
                    break
            if res=='':
                return ''
            word1=res
           
        return res

