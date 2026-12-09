from collections import Counter

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        Cs=Counter(s)
        Ct=Counter(t)

        if Ct==Cs:
            return True
        else:
            return False


