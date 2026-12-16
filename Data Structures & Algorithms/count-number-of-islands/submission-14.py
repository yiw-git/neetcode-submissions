class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        directions=[(0,1), (0,-1), (1,0),(-1,0)]
        ROWS=len(grid)
        COLS=len(grid[0])
        count=0

        def helper(r,c):
            if r<0 or c<0 or r>=ROWS or c>=COLS:
                return 
            if grid[r][c]=='0':
                return
            grid[r][c]='0'
            for dr, dc in directions:
                helper(r+dr,c+dc)

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c]=='1':
                    count+=1
                    helper(r,c)

        return count


