from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts=Counter(nums)

        heap=[]
        for val, freq in counts.items():
            heapq.heappush(heap, [freq,val])
            if len(heap)>k:
                heapq.heappop(heap)
        res=[]
        while heap:
            res.append(heapq.heappop(heap)[1])

        return res


