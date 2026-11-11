// Last updated: 11/11/2026, 12:33:51 AM
1class Solution {
2public:
3    int networkDelayTime(vector<vector<int>>& times, int n, int k) {
4        // create the dijkstra (0 at starting node, inf at all ohters)
5
6        // build graph
7        vector<vector<pair<int, int>>> adjList(n + 1);
8
9        for (auto& edge : times) {
10            int u = edge[0], v = edge[1], weight = edge[2];
11            adjList[u].push_back({v, weight});
12        }
13
14        // set the initial distances/signal timings
15        vector<int> dist(n + 1, INT_MAX);
16        dist[k] = 0;
17        
18        // {distance, node} - process shortest distance first
19        // set automatically sorts in ascending order (treat as prio que)
20        set<pair<int, int>> st;
21        st.insert({0, k});
22
23        while (!st.empty()) {
24            auto [currDist, node] = *st.begin();
25            st.erase(st.begin());
26
27            // skip if a shorter path already exists (stale data, make it bit more optimal)
28            if (currDist > dist[node]) continue;
29
30            // explore neighbros and update shorter paths
31            for (auto [nextNode, weight] : adjList[node]) {
32                if (currDist + weight < dist[nextNode]) {
33                    dist[nextNode] = currDist + weight;
34                    st.insert({dist[nextNode], nextNode});
35                }
36            }
37        }
38
39        int maxTime = 0;
40
41        // find when last node receives the signal
42        for (int i = 1; i <= n; i++) {
43            if (dist[i] == INT_MAX) return -1;
44            maxTime = max(maxTime, dist[i]);
45        }
46
47        return maxTime;
48
49    }
50};