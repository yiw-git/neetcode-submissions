class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        ROWS, COLS=len(matrix), len(matrix[0])
        res=[]
        directions=[(0,1), (1,0),(0,-1),(-1,0)]

        steps=[COLS, ROWS-1]
        d=0
        row, col=0,-1

        while steps[d%2]>0:
            dr,dc=directions[d]
            for _ in range(steps[d&1]):
                row+=dr
                col+=dc
                res.append(matrix[row][col])

            steps[d%2]-=1
            d=(d+1)%4

        return res