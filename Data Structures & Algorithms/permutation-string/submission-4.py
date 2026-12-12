class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        size=len(s1)
        if size>len(s2):
            return False
        target=[0]*26
        window=[0]*26

        for char in s1:
            target[ord(char)-ord('a')]+=1
        for right in range(len(s2)):
            window[ord(s2[right])-ord('a')]+=1
            if right>=size:
                window[ord(s2[right-size])-ord('a')]-=1
            if right>=size-1 and window==target:
                return True
        return False

        
        

        