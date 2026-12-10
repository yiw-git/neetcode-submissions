class Solution:

    def encode(self, strs: List[str]) -> str:
        if not strs:
            return ''
            
        encoded_str=''
        for word in strs:
            s_new=str(len(word))+'#'+word
            encoded_str+=s_new
        return encoded_str

    def decode(self, s: str) -> List[str]:
        if s=='':
            return []
        # "5#there2#is1#a4#cat."
        #two pointer, one pointer find strat idx, the second find end index
        left=right=0
        res=[]
        while left<=right and right<len(s) and left<len(s):
            length=''
            while s[left] in '0123456789':
                length+=s[left]
                left+=1
            if s[left]=='#':
                left+=1 #left=2
                right=left+int(length) 
                res.append(s[left:right])
                left=right
        return res


        
        
        



