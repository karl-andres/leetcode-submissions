// Last updated: 11/8/2026, 8:12:58 PM
1class Solution {
2public:
3    int coinChange(vector<int>& coins, int amount) {
4        vector<int> dp(amount + 1, amount + 1);
5
6        dp[0] = 0;
7
8        for (int i = 1; i <= amount; i++) {
9            for (int c : coins) {
10                if (i - c >= 0) {
11                    dp[i] = std::min(dp[i - c] + 1, dp[i]);
12                }
13            }
14        }
15
16        if (dp[amount] != amount + 1) {
17            return dp[amount];
18        } else {
19            return -1;
20        }
21    }
22};