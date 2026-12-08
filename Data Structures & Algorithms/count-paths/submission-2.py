class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        #create the 2 array
        arr=[[0]*n for i in range(m)]
        arr[0][0]=1

        for i in range(m):
            for j in range(n):
                if i==0 and j==0:
                    continue
                from_above=arr[i-1][j] if i>0 else 0
                from_left=arr[i][j-1] if j>0 else 0
                arr[i][j]=from_above+from_left

                
        return arr[-1][-1]
        #time Omn, space Omn
