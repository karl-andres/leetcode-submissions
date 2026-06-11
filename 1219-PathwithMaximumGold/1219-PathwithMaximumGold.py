# Last updated: 6/10/2026, 9:08:14 PM
1# a valid path is basically
2# no duplicates in a call stack, don't visit empty
3
4class Solution:
5    def getMaximumGold(self, grid: List[List[int]]) -> int:
6        rows, cols = len(grid), len(grid[0])
7
8        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
9
10        current = 0
11        maximum = 0
12        visited = set() # for tracking things currently in call stack
13
14        def dfs(r, c, visited):
15            nonlocal current
16            nonlocal maximum
17            # don't include if inside callstack or if cell is empty
18            if (r, c) in visited or grid[r][c] == 0:
19                return
20            
21            visited.add((r, c))
22            current += grid[r][c]
23
24            maximum = max(maximum, current)
25
26            for direction in directions:
27                dr, dc = r + direction[0], c + direction[1]
28                if dr >= 0 and dc >= 0 and dr < rows and dc < cols:
29                    dfs(dr, dc, visited)
30
31            visited.remove((r, c))
32            current -= grid[r][c]
33
34        for r in range(rows):
35            for c in range(cols):
36                if grid[r][c] == 0:
37                    continue
38                dfs(r, c, visited)
39        
40        return maximum