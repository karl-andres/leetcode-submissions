// Last updated: 11/7/2026, 11:13:39 PM
1#include <queue>
2using namespace std;
3
4// wtf need to review this bs
5
6class Solution {
7public:
8    int snakesAndLadders(vector<vector<int>>& board) {
9        int rows, cols;
10        rows = board.size();
11        cols = board[0].size();
12
13        vector<int> cell_cost(rows * cols + 1, -1);
14        cell_cost[1] = 0;
15
16        // bfs
17        queue<int> que;
18        que.push(1);
19
20        while (!que.empty()) {
21            int lvl_size = que.size();
22            for (int i = 0; i < lvl_size; i++) {
23                int curr = que.front();
24                que.pop();
25
26                if (curr == (rows * cols)) return cell_cost[curr];
27
28                // compute next square
29                for (int k = 1; k <= 6; k++) {
30                    int next = curr + k;
31
32                    if (next > (rows * cols)) {
33                        break;
34                    }
35
36                    int idx = next - 1;
37                    int rowFromBottom = idx / rows;
38                    int c = idx % cols;
39                    if (rowFromBottom % 2 == 1) c = cols - 1 - c;
40                    int r = rows - 1 - rowFromBottom;
41
42                    if (board[r][c] != -1) next = board[r][c];  // snake/ladder
43
44                    if (cell_cost[next] == -1) {
45                        cell_cost[next] = cell_cost[curr] + 1;
46                        que.push(next);
47                    }
48                }
49            }
50        }
51        return -1;
52    }
53};