# Last updated: 9/24/2026, 4:31:07 PM
1class Solution:
2    def numDecodings(self, s: str) -> int:
3        n = len(s)
4        dp = [0] * (n + 1)
5        dp[n] = 1
6        for i in range(n - 1, -1, -1):
7            if 1 <= int(s[i]) <= 9:
8                dp[i] += dp[i + 1]
9    
10            if (i <= n - 2) and 10 <= int(s[i:i+2]) <= 26:
11                dp[i] += dp[i + 2]
12        
13        return dp[0]