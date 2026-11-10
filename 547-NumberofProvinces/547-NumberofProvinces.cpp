// Last updated: 11/10/2026, 6:27:30 PM
1#include <unordered_set>
2
3class Solution {
4public:
5    int findCircleNum(vector<vector<int>>& isConnected) {
6        unordered_set<int> visited;
7
8        unordered_map<int, vector<int>> adj_list;
9
10        int res = 0;
11
12        // build map based adj list
13        for (int i = 0; i < isConnected.size(); i++) {
14            for (int j = 0; j < isConnected[0].size(); j++) {
15                if (i == j) continue;
16                if (isConnected[i][j] == 1) {
17                    adj_list[i].push_back(j);
18                }
19            }
20        }
21
22        for (int i = 0; i < isConnected.size(); i++) {
23            if (!visited.count(i)) {
24                this->dfs(i, visited, adj_list);
25                res++;
26            }
27        }
28
29        return res;
30
31    }
32
33    void dfs(int node, unordered_set<int> &visited, unordered_map<int, vector<int>> &adj_list) {
34        if (visited.count(node)) {
35            return;
36        }
37
38        visited.insert(node);
39
40        for (int i = 0; i < adj_list[node].size(); i++) {
41            dfs(adj_list[node][i], visited, adj_list);
42        }
43
44        return;
45    }
46};