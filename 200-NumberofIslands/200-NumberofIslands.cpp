// Last updated: 11/7/2026, 5:35:56 PM
1class Solution {
2public:
3    int numIslands(vector<vector<char>>& grid) {
4        int islands = 0;
5        int rows, cols;
6        rows = grid.size();
7        cols = grid[0].size();
8
9        for (int r = 0; r < rows; r++) {
10            for (int c = 0; c < cols; c++) {
11                // found island
12                if (grid[r][c] == '1') {
13                    this->dfs(r, c, rows, cols, grid);
14                    islands++;
15                }
16            }
17        }
18
19        return islands;
20    }
21    void dfs(int r, int c, int rows, int cols, vector<vector<char>>& grid) {
22        // out of bounds or zero check
23        if (r < 0 || r >= rows || c < 0 || c >= cols) {
24            return;
25        }
26
27        if (grid[r][c] == '0') {
28            return;
29        }
30
31        grid[r][c] = '0';
32
33        dfs(r + 1, c, rows, cols, grid);
34        dfs(r - 1, c, rows, cols, grid);
35        dfs(r, c + 1, rows, cols, grid);
36        dfs(r, c - 1, rows, cols, grid);
37
38        return;
39    }
40};