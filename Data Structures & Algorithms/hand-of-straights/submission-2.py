from collections import Counter
from typing import List
class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand)%groupSize!=0:
            return False
        
        count=Counter(hand)
        for start in sorted(hand):
            if count[start]==0:
                continue
                #it mean the card is already used
            for value in range(start, start+groupSize):
                if count[value]==0:
                    return False
                count[value]-=1
        return True
            