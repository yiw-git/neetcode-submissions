class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        #stack needs the hgiher temperatures
        #if stack is empty: 
        #stack only stores index
        #stack.append(30)
        #while check if 38 is bigger than stack[-1], 

        #until it is not bigger than stack[-1] then append it to tht end 
        n=len(temperatures)
        stack=[]
        res=[0]*n

        i=0
        while i<n:
            if not stack:
                stack.append(i)
                
                
            else:
                temp=temperatures[i]
                while stack:

                    if temp>temperatures[stack[-1]]:
                        lowdate=stack.pop()
                        diff=i-lowdate
                        res[lowdate]=diff
                    else:
                        stack.append(i)
                        break
                if not stack:
                    stack.append(i)
            i+=1
        return res



