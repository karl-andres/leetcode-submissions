# Last updated: 6/11/2026, 11:50:43 AM
1class Solution:
2    def assignEdgeWeights(self, edges: List[List[int]]) -> int:
3        MOD = 1_000_000_007
4        adj_list = defaultdict(list)
5
6        for u, v in edges:
7            adj_list[u].append(v)
8            adj_list[v].append(u)
9
10        max_depth = [0]
11
12        def dfs(node, parent):
13            depth = 0
14            for nei in adj_list[node]:
15                if nei == parent:
16                    continue
17                depth = max(depth, dfs(nei, node) + 1)
18            max_depth[0] = max(max_depth[0], depth)
19            return depth
20
21        dfs(1, 0)
22
23        return pow(2, max_depth[0] - 1, MOD)