class Solution:
    def checkValidString(self, s: str) -> bool:
        low=high=0
        #low means at least there are low left parentess
        for char in s:
            if char=='(':
                low+=1
                high+=1
                #there must be at least and at most xx right p to fit it
            elif char==')':
                low=max(0,low-1)
                #low -=1 use max avoid -1
                high-=1
            else:
                low=max(0,low-1) # * is right
                high+=1 # * is left

            if high<0:
                return False

        return low==0
                
