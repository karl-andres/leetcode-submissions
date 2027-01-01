# Last updated: 12/31/2026, 11:52:28 PM
1from collections import defaultdict
2
3class Solution:
4    def remainingMethods(self, n: int, k: int, invocations: List[List[int]]) -> List[int]:
5        adj = defaultdict(list)
6
7        # directed so only add the connection from u to v
8        for u, v in invocations:
9            adj[u].append(v)
10
11        sus = set()
12
13        def dfs(node):
14            if node in sus:
15                return
16
17            sus.add(node)
18
19            for neigh in adj[node]:
20                dfs(neigh)
21
22            return
23
24        dfs(k)
25        for u, v in invocations:
26            if u not in sus and v in sus:
27                return list(range(n))
28
29        return [i for i in range(n) if i not in sus]
30        
31        # res = set()
32        # for u, v in invocations:
33        #     if u not in sus:
34        #         res.add(u)
35        #     if v not in sus:
36        #         res.add(v)
37        #     if u not in sus and v in sus:
38        #         res.add(v)
39
40        # for i in range(n):
41        #     if i in sus:
42        #         continue
43        #     res.add(i)
44
45        # return list(res)
46