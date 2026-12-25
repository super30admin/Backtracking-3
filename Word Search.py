#Problem 2

# Let ROWS, COLS be grid size.
# Define dfs(r, c, i) meaning: "Can we match word[i...] starting from cell (r, c)?"
# Base case: if i == len(word), we matched all characters → return true.
# Fail cases: if out of bounds, current cell doesn't match word[i], or cell is already used ('#') → return false.
# Mark the cell as used (set it to '#').
# Try DFS in 4 directions with i + 1.
# Restore the cell back to its original character (backtrack).
# Run dfs(r, c, 0) from every cell (r, c). If any returns true, answer is true; otherwise false.

#T: O(m * 4^n)
#S: O(n), Where m is the number of cells in the board and n is the length of the word.

class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        rows, cols = len(board), len(board[0])
        directions = [(0,1), (0,-1), (1,0), (-1,0)]

        def dfs(r, c, i):
            if i == len(word):
                return True

            if r < 0 or r >= rows or  c < 0 or c >= cols or  board[r][c] == "#":
                return False

            if board[r][c] != word[i]:
                return False

            board[r][c] = "#"

            for dr, dc in directions:
                row, col = r + dr, c + dc

                if dfs(row, col, i+1):
                    return True

            board[r][c] = word[i]
            return False

        for r in range(rows):
            for c in range(cols):
                if dfs(r, c, 0):
                    return True

        return False