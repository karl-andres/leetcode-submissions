# Last updated: 5/17/2026, 12:38:26 PM
1class Solution:
2    def climbStairs(self, n: int) -> int:
3        if n <= 2:
4            return n
5        
6        second_last = 1
7        last = 2
8
9        for i in range(3, n + 1):
10            new = last + second_last
11            second_last = last
12            last = new
13        
14        return new