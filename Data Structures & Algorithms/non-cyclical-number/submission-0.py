class Solution:
    def isHappy(self, n: int) -> bool:
        
        def helper(s):
            
            s1=str(s)
            num=0
            for i in s1:
                num+=int(i)**2
            return num
        
        ls=set()
        s=n
        while True:
            
            val=helper(s)
            if val==1:
                return True
            if val in ls:
                return False
            ls.add(val)
            s=val