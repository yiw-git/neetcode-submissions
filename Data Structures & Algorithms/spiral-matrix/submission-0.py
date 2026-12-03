class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        if not matrix or not matrix[0]:
            return []
        rows, cols=len(matrix), len(matrix[0])
        directions=[(0,1), (1,0), (0,-1),(-1,0)]
        steps=[cols, rows-1]

        row, col=0,-1
        d=0
        result=[]

        while steps[d&1]>0:
            dr,dc=directions[d]
            for _ in range(steps[d&1]):
                row+=dr
                col+=dc
                result.append(matrix[row][col])
            steps[d&1]-=1
            d=(d+1)%4
        return result