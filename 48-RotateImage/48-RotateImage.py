# Last updated: 9/10/2026, 7:13:52 PM
1# so basically tranpose and reverse rows i think
2"""
3[
4[1,2,3]
5[4,5,6]
6[7,8,9]
7
8[1,4,7]
9[2,5,8]
10[3,6,9]
11]
12"""
13
14class Solution:
15    def rotate(self, matrix: List[List[int]]) -> None:
16        rows = len(matrix)
17        
18        
19        # transpose
20        for r in range(rows):
21            for c in range(r):
22                matrix[r][c], matrix[c][r] = matrix[c][r], matrix[r][c]
23                
24        for row in matrix:
25            row.reverse()
26        
27        
28        
29        
30        
31        
32        
33        
34        
35        
36        
37        
38        
39        
40        
41        
42        
43    
44    
45    
46    
47        # n = len(matrix)
48        
49        # for i in range(n):
50        #     for j in range(i + 1, n):
51        #         matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
52        #     for i in range(n):
53        #         matrix[i].reverse()
54        # return matrix