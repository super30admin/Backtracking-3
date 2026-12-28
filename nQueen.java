//Time Complexity: O(N^2 * N!)
//Space Complexity: O(N^2) for recursive stack
//Did this code successfully run on Leetcode : Yes
//Any problem you faced while coding this : No
// Approach: Use backtracking to place one queen in each row,
// checking that no other queen attacks it vertically or diagonally,
// and backtrack to explore other possible arrangements.

class Solution {
    List<List<String>> result;
    public List<List<String>> solveNQueens(int n) {
        result = new ArrayList<>();
        boolean[][] board = new boolean[n][n];
        helper(board, 0);
        return result;
    }
    private void helper(boolean[][] board, int row){
        //base
        if(row == board.length){
            List<String> li = new ArrayList<>();
            for(int i = 0; i < board.length; i++){
                StringBuilder sb = new StringBuilder();
                for(int j = 0; j < board.length; j++){
                    if(board[i][j]){
                        sb.append('Q');
                    }
                    else{
                        sb.append('.');
                    }
                }
                li.add(sb.toString());
            }
            result.add(li);
            return;
        }

        //logic
        for(int col = 0; col < board.length; col++){
            if(isSafe(board, row, col)){
                //action
                board[row][col] = true;
                //recursive
                helper(board, row+1);
                //backtrack
                board[row][col] = false;
            }
        }
    }
    private boolean isSafe(boolean[][] board, int row, int col){
        //column up
        for(int i = 0; i < row; i++){
            if(board[i][col] == true) return false;
        }
        //diagonal up right
        int i = row;
        int j = col;
        while(i >= 0 && j < board.length){
            if(board[i][j] == true) return false;
            i--;
            j++;
        }
        // diagonal up left
        i = row;
        j = col;
        while(i >= 0 && j >= 0){
            if(board[i][j] == true) return false;
            i--;
            j--;
        }
        return true;
    }
}