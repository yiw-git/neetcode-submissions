class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        def helper(ls: list):
            nums=[]
            for char in ls:
                if char!='.':
                    nums.append(int(char))

            if len(set(nums))!=len(nums):
                return False
            return True

        #every row
        for i in range(9):
            row=board[i][:]
            if not helper(row):
                return False
        for j in range(9):
            col=[board[i][j] for i in range(9)]
            if not helper(col):
                return False
        l1=[]
        for m in [0,3,6]:
            for n in [0,3,6]:
                l1.append([m,n])
        
        for m,n in l1:
            b1=[]
            for dr in range(3):
                for dc in range(3):
                    b1.append(board[m+dr][n+dc])
            if not helper(b1):
                return False
        return True

#this qusiton O1, O1, but for n board, On^2,sapce On

