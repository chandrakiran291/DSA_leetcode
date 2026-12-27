class Solution:
    def solveNQueens(self, n: int) -> list[list[str]]:
        result = []
        def isSafe(row, col, board, n):
            duprow = row
            dupcol=col
            while row>=0 and col>=0:
                if board[row][col]=="Q": return False
                row -=1
                col -=1
            
            row = duprow
            col=dupcol
            while col>=0:
                if board[row][col]=="Q": return False
                col-=1
            
            row = duprow
            col = dupcol
            while col>=0 and row<n:
                if board[row][col]=="Q": return False
                col-=1
                row+=1
            
            return True

        def backtrack(col, board, n):
            if col==n:
                result.append(["".join(r) for r in board])
                return
            
            for row in range(0, n):
                if isSafe(row, col, board, n):
                    board[row][col]="Q"
                    backtrack(col+1, board, n)
                    board[row][col]="."
            
        backtrack(0, [["."]*n for i in range(n)], n)
        return result


