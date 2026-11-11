// Last updated: 11/11/2026, 3:20:41 PM
1#include <queue>
2
3class Solution {
4public:
5    vector<int> findOrder(int numCourses, vector<vector<int>>& prerequisites) {
6        std::vector<int> indegree_cnt(numCourses, 0);
7
8        std::queue<int> que;
9
10        std::vector<int> result;
11
12        std::unordered_map<int, vector<int>> adj_list;
13
14        // initialize all curr indegrees
15        for (auto& edge : prerequisites) {
16            indegree_cnt[edge[0]]++;
17            adj_list[edge[1]].push_back(edge[0]); // mapping out degree to corresponding indegree node
18        }
19
20        // push all ready nodes to queue
21        for (int i = 0; i < indegree_cnt.size(); i++) {
22            if (indegree_cnt[i] == 0) {
23                que.push(i);
24            }
25        }
26
27        while (!que.empty()) {
28            int u = que.front();
29            result.push_back(u);
30            que.pop();
31
32            // decrement corresponding indegrees and add if it becomes ready
33            for (int i = 0; i < adj_list[u].size(); i++) {
34                int v = adj_list[u][i];
35                indegree_cnt[v]--;
36                if (indegree_cnt[v] == 0) {
37                    que.push(v);
38                }
39            }
40        }
41
42        if (result.size() == numCourses) {
43            return result;
44        } else {
45            return {};
46        }
47
48    }
49};