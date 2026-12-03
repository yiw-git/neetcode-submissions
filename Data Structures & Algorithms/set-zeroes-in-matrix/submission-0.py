class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        ROWS, COLS=len(matrix), len(matrix[0])
        zeros=[]
        for i in range(ROWS):
            for j in range(COLS):
                if matrix[i][j]==0:
                    zeros.append((i,j))
        def helper(row, col):
            for c in range(COLS):
                matrix[row][c]=0
            for r in range(ROWS):
                matrix[r][col]=0

        for row, col in zeros:
            
            helper(row, col)
        
        #return matrix
        