# Last updated: 6/3/2026, 9:26:22 PM
1class Solution:
2    def totalWaviness(self, num1: int, num2: int) -> int:
3        waviness = 0
4        for i in range(num1, num2 + 1):
5            if len(str(i)) < 3:
6                continue
7            str_num = str(i)
8
9            for j in range(1, len(str_num) - 1):
10                if (str_num[j] > str_num[j - 1] and str_num[j] > str_num[j + 1]) or (str_num[j] < str_num[j - 1] and str_num[j] < str_num[j + 1]):
11                    waviness += 1
12        
13        return waviness