from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts=Counter(nums)
        by_freq=defaultdict(list)

        for num, freq in counts.items():
            by_freq[freq].append(num)

        res=[]
        
        for freq in range(len(nums),0,-1):
            for num in by_freq[freq]:
                res.append(num)
                if len(res)==k:
                    return res



