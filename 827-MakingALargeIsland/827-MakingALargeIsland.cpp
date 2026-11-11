// Last updated: 11/11/2026, 2:30:43 AM
1class Solution {
2public:
3    int largestIsland(vector<vector<int>>& grid) {
4        std::unordered_map<int, int> id_to_size;
5        int mx = 0;
6
7        int id = 2;
8
9        int directions[4][2] = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
10
11        // first pass to id islands and give them nums
12        for (int i = 0; i < grid.size(); i++) {
13            for (int j = 0; j < grid[0].size(); j++) {
14                // found island, we id it and find it's size
15                if (grid[i][j] == 1) {
16                    this->identifyIslands(grid, id_to_size, id, {i, j});
17                    id++;
18                }
19            }
20        }
21
22        // second pass to identify largest possible
23        for (int i = 0; i < grid.size(); i++) {
24            for (int j = 0; j < grid[0].size(); j++) {
25                // calc the largest
26                if (grid[i][j] == 0) {
27                    int curr_num = 1;
28                    std::unordered_set<int> curr_ids;
29                    for (auto& dir : directions) {
30                        int next_i = i + dir[0];
31                        int next_j = j + dir[1];
32                        if ((next_i >= 0 && next_i < grid.size()) && (next_j >= 0 && next_j < grid[0].size())){
33                            int id = grid[next_i][next_j];
34                            if (id == 0 || curr_ids.count(id)) {
35                                continue;
36                            } else {
37                                curr_num += id_to_size[id];
38                                curr_ids.insert(id);
39                            }
40                        }
41                            
42                    }
43                    mx = std::max(mx, curr_num);
44                }
45            }
46        }
47
48        if (mx == 0) {
49            return grid.size() * grid[0].size();
50        } else {
51            return mx;
52        }
53
54    }
55
56    void identifyIslands(vector<vector<int>>& grid, std::unordered_map<int, int> &id_to_size, int id, pair<int,int> cell) {
57        if ((cell.first < 0 || cell.first >= grid.size()) || (cell.second < 0 || cell.second >= grid[0].size())) return;
58        if (grid[cell.first][cell.second] == id) return;
59        if (grid[cell.first][cell.second] == 0) return;
60
61        grid[cell.first][cell.second] = id;
62        id_to_size[id]++;
63
64        identifyIslands(grid, id_to_size, id, {cell.first + 1, cell.second});
65        identifyIslands(grid, id_to_size, id, {cell.first - 1, cell.second});
66        identifyIslands(grid, id_to_size, id, {cell.first, cell.second + 1});
67        identifyIslands(grid, id_to_size, id, {cell.first, cell.second - 1});
68
69        return;
70    }
71};