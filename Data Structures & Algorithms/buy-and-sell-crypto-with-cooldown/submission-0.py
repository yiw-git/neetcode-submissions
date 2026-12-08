class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if len(prices)==1:
            return 0
        arr=[[0]*2 for i in range(len(prices))]
        #0 until ith day, no coin; 1 has coin 
        arr[0][0]=0
        arr[0][1]=-prices[0]
        arr[1][0]=max(arr[0][0], arr[0][1]+prices[1])
        arr[1][1]=max(arr[0][0]-prices[1], arr[0][1])
        for i in range(2,len(prices)):
            arr[i][0]=max(arr[i-1][1]+prices[i], arr[i-1][0])
            arr[i][1]=max(arr[i-1][1], arr[i-2][0]-prices[i])
        return max(arr[-1][0], arr[-1][1])

        