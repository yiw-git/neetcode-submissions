class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        #create dict to record last occurrance
        lastshow={char:idx for idx, char in enumerate(s)}

        left=0
        right=0
        res=[]
        for i, char in enumerate(s):
            right=max(right, lastshow[char])
            
            if i==right:
                res.append(right-left+1)
                left=right+1
               
        return res


#time On, space O1 because there are only 26 char