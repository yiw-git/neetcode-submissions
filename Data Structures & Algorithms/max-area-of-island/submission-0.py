class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:

        directions=[(0,1), (0,-1), (1,0),(-1,0)]
        ROWS=len(grid)
        COLS=len(grid[0])

        def helper(r,c,count)->int:
            if r<0 or c<0 or r>=ROWS or c>=COLS:
                return count
            if grid[r][c]==0:
                return count
            else:
                count+=1
            grid[r][c]=0
            for dr, dc in directions:
                count=helper(r+dr,c+dc,count)
            return count
        max_count=0
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c]==1:
                    
                    count=helper(r,c, 0)
                    max_count=max(max_count, count)

        return max_count

#time is O(m*n), space is 0(m*n)