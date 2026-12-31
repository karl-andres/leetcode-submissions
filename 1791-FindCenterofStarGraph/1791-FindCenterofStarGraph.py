# Last updated: 12/31/2026, 2:56:45 PM
1from collections import defaultdict
2
3class Solution:
4    def findCenter(self, edges: list[list[int]]) -> int:
5        # create and adj list
6        adj = defaultdict(list)
7
8        for u, v in edges:
9            adj[u].append(v)
10            adj[v].append(u)
11
12        for node, outgoing in adj.items():
13            if len(outgoing) > 1:
14                return node
15
16        return None