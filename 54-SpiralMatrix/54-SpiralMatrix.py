# Last updated: 6/9/2026, 5:39:56 PM
1class Solution:
2    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
3        res = []
4
5        while matrix:
6            # go thorugh top row
7            res.extend(matrix[0])
8            matrix.pop(0)
9
10            if matrix and matrix[0]:
11                for i in range(len(matrix)):
12                    res.append(matrix[i][-1])
13                    matrix[i].pop()
14            
15            if matrix:
16                res.extend(reversed(matrix[-1]))
17                matrix.pop(-1)
18            
19            if matrix and matrix[0]:
20                for i in range(len(matrix) - 1, -1, -1):
21                    res.append(matrix[i][0])
22                    matrix[i].pop(0)
23            
24        return res
25