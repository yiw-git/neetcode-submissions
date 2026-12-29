class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        closeToopen={')':'(', ']':'[','}':'{'}

        for i in range(len(s)):
            char=s[i]
            if char in closeToopen.values():
                stack.append(char)
            elif char in closeToopen.keys():
                if not stack:
                    return False
                left=stack.pop()
                if left==closeToopen[char]:
                    i+=1 
                else:
                    return False
            else:
                return False
        if stack:
            return False
        else:
            return True