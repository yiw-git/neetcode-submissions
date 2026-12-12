class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        #[3, ]
        ss=sorted((zip(position, speed)), reverse=True)

        prev_time=0
        fleet=0
        for pos, spe in ss:
            time=(target-pos)/spe

            if time>prev_time:
                fleet+=1
                prev_time=time
            else:
                pass
        return fleet

