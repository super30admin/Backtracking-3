//Time Complexity:O(M × N × 3^L)
//Space Complexity: O(L)
//Did this code successfully run on Leetcode : Yes
//Any problem you faced while coding this : No
// Approach: Use DFS and backtracking to search for the word in all four directions,
// marking visited cells and restoring them after exploration.

class Solution {
    int[][] dirs;
    public boolean exist(char[][] board, String word) {
        int m = board.length;
        int n = board[0].length;
        dirs = new int[][]{{1,0}, {0,1}, {-1,0}, {0,-1}};
        for(int i = 0; i < m; i++){
            for(int j = 0; j < n; j++){
                if(board[i][j] == word.charAt(0)){
                    if(helper(board, word, i, j, 0, m, n)) return true;
                }
            }
        }
        return false;

    }
    private boolean helper(char[][] board, String word, int i, int j, int idx, int m, int n){
        //base
        if( idx == word.length()) return true;
        if(i < 0 || j < 0 || i == m || j == n || board[i][j] == '#') return false;

        //logic
        if(board[i][j] == word.charAt(idx)){
            //action
            board[i][j] = '#';
            //recursive
            for(int[] dir: dirs){
                int nr = i + dir[0];
                int nc = j + dir[1];
                if(helper(board, word, nr, nc, idx+ 1, m, n)) return true;
            }
            //backtrack;
            board[i][j] = word.charAt(idx);
        }
        return false;
    }
}