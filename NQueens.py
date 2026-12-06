class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        result = []
        board = [["."] * n for _ in range(n)]

        cols = set()
        diagonals = set()
        anti_diagonals = set()

        def backtrack(row):
            if row == n:
                result.append(["".join(r) for r in board])
                return

            for col in range(n):
                diagonal = row - col
                anti_diagonal = row + col

                if (col in cols or
                    diagonal in diagonals or
                    anti_diagonal in anti_diagonals):
                    continue

                # Place the queen
                board[row][col] = "Q"
                cols.add(col)
                diagonals.add(diagonal)
                anti_diagonals.add(anti_diagonal)

                backtrack(row + 1)

                # Remove the queen and try another position
                board[row][col] = "."
                cols.remove(col)
                diagonals.remove(diagonal)
                anti_diagonals.remove(anti_diagonal)

        backtrack(0)
        return result

# Time Complexity: O(n! * n)
# Space Complexity: O(n^2) for the board, excluding output