#Problem 1

# Instead of checking the board every time to see if a queen is safe, we remember the attacked positions using hash sets.
# For any queen at position (row, col):
#   Column conflict → same col
#   Positive diagonal conflict → same (row + col)
#   Negative diagonal conflict → same (row - col)
# By storing these in sets, we can check whether a position is safe in O(1) time.
# We still place one queen per row, move row by row, and backtrack when a placement leads to a conflict.

# Algorithm
# Use three hash sets:
#   col → tracks used c (columns)
#   posDiag → tracks (row + col)
#   negDiag → tracks (row - col)

# Initialize an empty n x n board with ".".

# Start backtracking from row 0.

# For the current r (row):
#   Try every c (column)
#   If c, (r + c), or (r - c) is already in the sets → skip

# If safe:
#   Add c, (r + c), (r - c) to the sets
#   Place "Q" on the board
#   Recurse to the next row

# If all rows are filled:
#   Convert the board into a list of strings and save it.

# Backtrack:
#   Remove the queen from the board
#   Remove entries from all sets

# Continue until all valid configurations are found.




#T: O(n!)
#S: O(n^2)

class Solution:
    def solveNQueens(self, n: int) -> list[list[str]]:
        cols = set()
        posDiag = set()
        negDiag = set()
        res = []
        board = [["."] * n for i in range(n)]

        def dfs(r):
            if r == n:
                copy = ["".join(row) for row in board]
                res.append(copy)
                return

            for c in range(n):
                if c in cols or (r-c) in negDiag or (r+c) in posDiag:
                    continue

                cols.add(c)
                posDiag.add(r+c)
                negDiag.add(r-c)
                board[r][c] = "Q"

                dfs(r+1)

                cols.remove(c)
                posDiag.remove(r+c)
                negDiag.remove(r-c)
                board[r][c] = "."

        dfs(0)
        return res
