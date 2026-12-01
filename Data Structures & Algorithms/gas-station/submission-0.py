class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        start = 0
        cur_gas = 0
        total_gas = 0

        for right in range(len(gas)):
            diff = gas[right] - cost[right]
            cur_gas += diff
            total_gas += diff

            if cur_gas < 0:
                start = right + 1
                cur_gas = 0

        return start if total_gas >= 0 else -1