# Time Complexity : O(N!)
# Space Complexity : O(N^2)
# Did this code successfully run on Leetcode : Yes
# Any problem you faced while coding this : No
#Approach: 1. Create the board for the given n and do backtracking on it.
#          2. At each row, check if the row is out of bounds, which will only happen if we successfully place n queens, append the formed board to the res array.
#          3. Only recurse on valid cells by checking the three visited sets to avoid unnecessary calls.


class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        board = [["."] * n for _ in range(n)]
        posDiag = set()
        negDiag = set()
        cols = set()
        res = []
        def backtrack(row):
            if row == n:
                res.append(["".join(r) for r in board])
                return
            
            for col in range(n):
                if col in cols or (row + col) in negDiag or (row - col) in posDiag:
                    continue
                
                cols.add(col)
                posDiag.add(row - col)
                negDiag.add(row + col)
                board[row][col] = "Q"

                backtrack(row + 1)

                cols.remove(col)
                posDiag.remove(row - col)
                negDiag.remove(row + col)
                board[row][col] = "."
        backtrack(0)
        return res