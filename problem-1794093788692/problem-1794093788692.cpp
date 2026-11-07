// Last updated: 11/7/2026, 6:23:08 PM
1#include <queue>
2
3class Solution {
4public:
5    int orangesRotting(vector<vector<int>>& grid) {
6        std::queue<std::tuple<int, int>> que;
7
8        int minutes = 0;
9
10        int rows, cols;
11        rows = grid.size();
12        cols = grid[0].size();
13
14        // intialize queue
15        for (int r = 0; r < rows; r++) {
16            for (int c = 0; c < cols; c++) {
17                if (grid[r][c] == 2) {
18                    que.push(std::make_tuple(r, c));
19                }
20            }
21        }
22
23        // begin infection
24        while (!que.empty()) {
25            int curr_minute_size = que.size();
26            for (int i = 0; i < curr_minute_size; i++) {
27                auto [grid_r, grid_c] = que.front();
28                que.pop();
29
30                // add children
31                if (grid_r + 1 >= 0 && grid_r + 1 < rows && grid_c >= 0 && grid_c < cols && grid[grid_r + 1][grid_c] == 1) {
32                    grid[grid_r + 1][grid_c] = 2;
33                    que.push(std::make_tuple(grid_r + 1, grid_c));
34                }
35                if (grid_r - 1 >= 0 && grid_r - 1 < rows && grid_c >= 0 && grid_c < cols && grid[grid_r - 1][grid_c] == 1) {
36                    grid[grid_r - 1][grid_c] = 2;
37                    que.push(std::make_tuple(grid_r - 1, grid_c));
38                }
39                if (grid_r >= 0 && grid_r < rows && grid_c + 1 >= 0 && grid_c + 1 < cols && grid[grid_r][grid_c + 1] == 1) {
40                    grid[grid_r][grid_c + 1] = 2;
41                    que.push(std::make_tuple(grid_r, grid_c + 1));
42                }
43                if (grid_r >= 0 && grid_r < rows && grid_c - 1 >= 0 && grid_c - 1 < cols && grid[grid_r][grid_c - 1] == 1) {
44                    grid[grid_r][grid_c - 1] = 2;
45                    que.push(std::make_tuple(grid_r, grid_c - 1));
46                }
47            }
48            if (!que.empty()) {
49                minutes++;
50            }
51        }
52        // check if fresh still
53        for (int r = 0; r < rows; r++) {
54            for (int c = 0; c < cols; c++) {
55                if (grid[r][c] == 1) {
56                    return -1;
57                }
58            }
59        }
60        return minutes;
61
62        // jesus chirst this codde is shit
63    }
64};