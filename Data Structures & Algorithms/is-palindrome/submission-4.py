class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleans=''
        for char in s:
            if char.isalnum():
                cleans+=char.lower()
        left, right=0, len(cleans)-1
        while left<=right and right>=0 and left<len(cleans):
            if cleans[left]==cleans[right]:
                left+=1
                right-=1
            else:
                return False
        return True 