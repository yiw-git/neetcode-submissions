class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        lencoin=len(coins)
        arr=[[0]*lencoin for i in range(amount+1)]

        #when target=0, then impute the row to 0
        for i in range(lencoin):
            arr[0][i]=1

        #for first coin, impute 1 for num%coin=0
        for target in range(1,amount+1):
            if target%coins[0]==0:
                arr[target][0]=1

        for j in range(1,lencoin):
            coin=coins[j]
            for target in range(1,amount+1):
                arr[target][j]=arr[target][j-1]

                if target>=coins[j]:
                    arr[target][j]+=arr[target-coin][j]
        return arr[amount][-1]
                    
                    
