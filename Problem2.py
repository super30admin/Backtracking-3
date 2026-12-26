# Time Complexity : O(M*N*3^L) : L is the length of the word
# Space Complexity : O(L)
# Did this code successfully run on Leetcode : Yes
# Any problem you faced while coding this : No
#Approach: 1. The prechecks make sure we don't recurse on impossible cases. Check if len of word is more than the total cells, check for each char, if board has atleast as many char as word, reverse the word if the first char count is more than the last to reduce backtrack initial calls.
#          2. Loop through the board and find the first char of the word and then mark it as visisted and recurse on the its neighbors.
#          3. Move the idxx pointer on the given word with every valid match and reverse the visited when the current recursion level ends. At the end, if the word can be formed, idx will be out of bounds and we can return True.


class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        dirs = ((-1,0), (1,0), (0,-1), (0,1))
        ROWS = len(board)
        COLS = len(board[0])

        if len(word) > ROWS * COLS:
            return False

        freqWord = Counter(word)
        freqBoard = Counter()

        for row in board:
            for char in row:
                freqBoard[char] += 1

        if not freqWord <= freqBoard:
            return False

        if freqBoard[word[0]] > freqBoard[word[-1]]:
            word = word[::-1]

        def _backtrack(r, c, idx):
            if idx == len(word):
                return True


            for dr, dc in dirs:
                nr = r + dr
                nc = c + dc

                if 0 <= nr < ROWS and 0 <= nc < COLS and board[nr][nc] == word[idx]:
                    board[nr][nc] = '#'
                    if _backtrack(nr, nc, idx + 1):
                        return True
                    board[nr][nc] = word[idx]
            return False
        
        for cr in range(ROWS):
            for cc in range(COLS):
                if board[cr][cc] == word[0]:
                    board[cr][cc] = '#'
                    if _backtrack(cr, cc, 1):
                        return True
                    board[cr][cc] = word[0]
        return False
