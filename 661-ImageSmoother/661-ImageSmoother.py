# Last updated: 6/8/2026, 10:49:44 PM
1class Solution:
2    def imageSmoother(self, img: List[List[int]]) -> List[List[int]]:
3        rows, cols = len(img), len(img[0])
4        res = [[0] * cols for _ in range(rows)]
5        
6        surrounding_8 = [(-1, -1),(1, 1),(1, -1),(-1, 1),(0, -1),(0, 1),(-1, 0),(1, 0)]
7
8        for r in range(rows):
9            for c in range(cols):
10                total = img[r][c]
11                total_cells = 1
12                for direction in surrounding_8:
13                    dr, dc = r + direction[0], + c + direction[1]
14                    if dr < 0 or dr >= rows or dc < 0 or dc >= cols:
15                        continue
16                    total += img[dr][dc]
17                    total_cells += 1
18
19                res[r][c] = total // total_cells
20
21        return res