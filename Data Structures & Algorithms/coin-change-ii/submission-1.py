class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        if not coins:
            return 1 if amount==0 else 0
        
        arr=[[0]*len(coins) for _ in range(amount+1)]
        # 金额为 0：什么都不选，算 1 种组合
        for j in range(len(coins)):
            arr[0][j]=1
        # 第一列：只能使用 coins[0]    
        for a in range(1, amount+1):
            if a%coins[0]==0:
                arr[a][0]=1
        # 从第二列开始填表  
        for j in range(1, len(coins)):
            for target in range(1, amount+1):
                coin=coins[j]
                arr[target][j]=arr[target][j-1] #impute form the previous column

                if target>=coin:
                    arr[target][j]+=arr[target-coin][j]
        return arr[amount][-1]


