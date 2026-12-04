class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        d1=digits.copy()
        multiply=1
        res=0
        for i in range(len(d1)-1,-1,-1):
            res+=d1[i]*multiply
            multiply*=10
        res+=1

        return list(str(res))