class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res=defaultdict(list)
        for word in strs:
            s=[0]*26
            for char in word:
                idx=ord(char)-ord('a')
                s[idx]+=1
            res[tuple(s)].append(word)
        return list(res.values())

