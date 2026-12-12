class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        dict1={}
        left=0
        right=0
        longest=0
        while right<len(s):
            char=s[right]
            dict1[char]=dict1.get(char,0)+1

            while right-left+1-max(dict1.values())>k:
                dict1[s[left]]-=1
                left+=1
            longest=max(longest, right-left+1)
            right+=1
        return longest












