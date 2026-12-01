class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        left=0
        cur_gas=0
        total_gas=0
        
        for right in range(len(gas)):
            dif=gas[right]-cost[right]
            cur_gas+=dif
            total_gas+=dif
            if cur_gas<0:
                right+=1
                left=right
                cur_gas=0
            else:
                right+=1
        return left if total_gas>=0 else -1