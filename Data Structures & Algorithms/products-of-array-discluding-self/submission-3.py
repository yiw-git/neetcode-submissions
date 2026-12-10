class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        #for 2, two values times together, 1 and 24, 
        n=len(nums)
        #[3,5,7,9]
        #pres=[1,3,3*5,3*5*7], ideal ends=[5*7*9, 7*9, 9,1]
        pres=[1]
        product=1
        for p1 in range(n-1): #3,5,7
            product*=nums[p1]
            pres.append(product)
        ends=[1]
        product=1
        for p2 in range(n-1,0,-1):
            product*=nums[p2]
            ends.append(product)
        #ends=[1,9,9*7, 9*7*5]
        res=[]
        for i in range(n):
            res.append(pres[i]*ends[n-1-i])
            #i=0,1,2,3
            #n=4, n-1=3, n-1-i--> 3,2,1,0
        return res



