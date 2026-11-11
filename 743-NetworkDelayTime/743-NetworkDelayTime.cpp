// Last updated: 11/11/2026, 5:04:45 PM
1/**
2dijkstra algo (greedy algo)
3
4build graph
5
6initialize all distances to nodes to infinity except
7the starting node
8
9start off with the starting nodes bc it's distnace is the shortest
10
11at each node we calculate and update the distances to it's neighbors
12(ex. node1 -> node2, if we are at node1 we update the distance to node2 if it's shorter than
13what's labelled at ndoe2)
14
15we then push those to the prio queue
16
17once we have visited all
18
19iterate through distances to find the maximum number bc that is technically the
20minimum amount of time to get to every node (that's the last node)
21*/
22
23
24class Solution {
25public:
26    int networkDelayTime(vector<vector<int>>& times, int n, int k) {
27        // build graph
28        std::vector<vector<pair<int, int>>> adj_list(n + 1);
29
30        for (auto& edge : times) {
31            int u = edge[0], v = edge[1], weight = edge[2];
32            adj_list[u].push_back({v, weight});
33        }
34
35        // set all distances to inf (INT_MAX) except starting node
36        vector<int> dist(n + 1, INT_MAX);
37        dist[k] = 0;
38
39        // prio queue with min heap (here we use std::set bc it automatically sorts in ascending order in c++)
40        std::set<pair<int, int>> st;
41        st.insert({0, k});
42
43        while (!st.empty()) {
44            auto [curr_dist, u] = *st.begin(); // equivalent to .top()/.front()
45            st.erase(st.begin()); // equivalent to .pop()
46
47            if (dist[u] < curr_dist) {
48                continue;
49            }
50
51            for (auto& edge : adj_list[u]) {
52                int v = edge.first, weight = edge.second;
53                if (dist[u] + weight < dist[v]) {
54                    dist[v] = dist[u] + weight;
55                    st.insert({dist[v], v});
56                }
57            }
58        }
59
60        int mx = 0;
61
62        for (int i = 1; i <= n; i++) {
63            if (dist[i] == INT_MAX) return -1;
64            mx = std::max(mx, dist[i]);
65        }
66
67        return mx;
68    }
69};