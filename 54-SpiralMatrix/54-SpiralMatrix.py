# Last updated: 6/9/2026, 5:40:52 PM
1class Solution:
2    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
3        res = []
4
5        while matrix:
6            if matrix:
7                # go through top row
8                for i in range(len(matrix[0])):
9                    res.append(matrix[0][i])
10                
11                # pop top row
12                matrix.pop(0)
13            if matrix and matrix[-1]:
14                # go down right column
15                for i in range(len(matrix)):
16                    res.append(matrix[i][-1])
17
18                    # pop right column
19                    matrix[i].pop(-1)
20            if matrix:
21                # go back on bottom row
22                for i in range(len(matrix[0]) - 1, -1, -1):
23                    res.append(matrix[-1][i])
24                
25                # pop bottom row
26                matrix.pop(-1)
27            if matrix and matrix[0]:
28                # go up left column
29                for i in range(len(matrix) - 1, -1, -1):
30                    res.append(matrix[i][0])
31                    print(res)
32
33                    # pop left column
34                    matrix[i].pop(0)
35        
36        return res