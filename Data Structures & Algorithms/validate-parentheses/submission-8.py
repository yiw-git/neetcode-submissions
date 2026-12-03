class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        d1={')':'(',']':'[','}':'{'}
        for c in s: #time O(n)
            if c not in d1:
                stack.append(c) #space O(n)
            else:
                if stack and stack[-1]==d1[c]:
                    stack.pop()
                else:
                    return False
        if stack == []:
            return True
        else:
            return False

#time O(n), space O(n)