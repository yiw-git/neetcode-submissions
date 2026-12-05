class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        if num1[0]=='0' or num2[0]=='0':
            return '0'
        n1=int(num1)
        n2=int(num2)

        res=n1*n2
        return str(res)