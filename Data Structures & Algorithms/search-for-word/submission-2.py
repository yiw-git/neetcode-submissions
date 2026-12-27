class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ROWS, COLS=len(board), len(board[0])
        visited=set()

        directions=[(0,1),(0,-1),(1,0),(-1,0)]
        def dfs(row,col,idx):
            
            if row>=ROWS or col>=COLS or row<0 or col<0 or (row,col) in visited:
                return False
            if board[row][col]==word[idx]:
                if idx+1==len(word):
                    return True
                visited.add((row,col))
                idx+=1
                for dr, dc in directions:
                    
                    if dfs(row+dr, col+dc,idx):
                        return True
                visited.remove((row,col))
            else:
                return False
                
        idx=0
        for row in range(ROWS):
            for col in range(COLS):
                if dfs(row, col,idx):
                    return True
                
        return False