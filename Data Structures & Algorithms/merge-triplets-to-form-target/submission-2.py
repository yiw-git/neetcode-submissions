class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        tris=triplets.copy()

        ls=[False, False, False]
        for tri in tris:
            if any(tri[i]>target[i] for i in range(3)):
                continue
            for i in range(3):
                if tri[i]==target[i]:
                    ls[i]=True
        return all(ls)
                


