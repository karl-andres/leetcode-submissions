# Last updated: 5/17/2026, 9:59:15 PM
1from collections import deque
2
3class Solution:
4    def orangesRotting(self, grid: List[List[int]]) -> int:
5        rows, cols = len(grid), len(grid[0])
6        directions = [(-1, 0),(1, 0),(0, -1),(0, 1)]
7        infected = 2
8        queue = deque()
9        fresh = 1
10        fresh_count = 0
11
12        for r in range(rows):
13            for c in range(cols):
14                if grid[r][c] == infected:
15                    queue.append((r, c))
16                elif grid[r][c] == fresh:
17                    fresh_count += 1
18                
19        minutes = 0
20
21        if fresh_count == 0:
22            return 0
23
24        while queue:
25            for _ in range(len(queue)):
26                current = queue.popleft()
27                curr_row, curr_col = current[0], current[1]
28                grid[curr_row][curr_col] = 3 # use the number 3 to mark as already visited
29
30                for direction in directions:
31                    dr, dc = direction[0], direction[1]
32                    new_row, new_col = curr_row + dr, curr_col + dc
33                    if 0 <= new_row < rows and 0 <= new_col < cols and grid[new_row][new_col] == fresh:
34                        fresh_count -= 1
35                        grid[new_row][new_col] = 2
36                        queue.append((new_row, new_col))
37            if queue:
38                minutes += 1
39        
40        if fresh_count > 0:
41            return -1
42
43        return minutes