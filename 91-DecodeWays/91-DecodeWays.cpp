// Last updated: 11/11/2026, 4:18:12 PM
1/**
2
3dp [3, 2, 1, 1]
4
5*/
6
7class Solution {
8public:
9    int numDecodings(string s) {
10        vector<int> dp(s.size() + 1, 0);
11        dp[s.size()] = 1;
12
13        for (int i = s.size() - 1; i >= 0; i--) {
14            if (s[i] != '0') {
15                dp[i] += dp[i + 1];
16            }
17
18            if (i + 1 < s.size()) {
19                int two = (s[i] - '0') * 10 + (s[i + 1] - '0');
20                if (two >= 10 && two <= 26) {
21                    dp[i] += dp[i + 2];
22                }
23            }
24        }
25
26        return dp[0];
27    }
28};