// Last updated: 11/11/2026, 2:14:54 PM
1class Solution {
2public:
3    vector<int> parent;
4
5    vector<int> findRedundantConnection(vector<vector<int>>& edges) {
6        parent.resize(edges.size() + 1);
7
8        for (int i = 1; i <= edges.size(); i++) {
9            parent[i] = i;
10        }
11
12        for (auto& edge : edges) {
13            int u = edge[0], v = edge[1];
14            int root_u = find(u);
15            int root_v = find(v);
16            if (root_u == root_v) {
17                return edge;
18            }
19
20            parent[root_v] = root_u;
21
22        }
23
24        return {};
25
26
27    }
28
29    int find(int x) {
30        while (parent[x] != x) {
31            parent[x] = parent[parent[x]];
32            x = parent[x];
33        }
34        return x;
35    }
36};