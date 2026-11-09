// Last updated: 11/9/2026, 1:00:37 AM
1class Solution {
2public:
3    int uniquePaths(int m, int n) {
4        vector<vector<int>> grid(m, std::vector<int>(n, 1));
5
6        for (int r = 1; r < m; r++) {
7            for (int c = 1; c < n; c++) {
8                grid[r][c] = grid[r - 1][c] + grid[r][c - 1];
9            }
10        }
11
12        return grid[grid.size() - 1][grid[0].size() - 1];
13    }
14};