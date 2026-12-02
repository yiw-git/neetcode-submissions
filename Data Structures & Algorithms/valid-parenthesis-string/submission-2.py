class Solution:
    def checkValidString(self, s: str) -> bool:
        left=[]
        stars=[]
        for i, char in enumerate(s):
            if char=='(':
                left.append(i)
            elif char=='*':
                stars.append(i)
            else:
                if left:
                    left.pop()
                elif stars:
                    stars.pop()
                else:
                    return False
        
        while left and stars:
            if left.pop()>stars.pop():
                return False
        return not left 