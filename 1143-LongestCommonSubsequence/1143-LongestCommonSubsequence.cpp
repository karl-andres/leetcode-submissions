// Last updated: 11/9/2026, 1:11:14 PM
1// review
2
3class Solution {
4public:
5    int longestCommonSubsequence(string text1, string text2) {
6        int text1_size = text1.size();
7        int text2_size = text2.size();
8        std::vector<vector<int>> dp(text1_size + 1, vector<int>(text2_size + 1, 0));
9
10        for (int i = 1; i <= text1_size; i++) {
11            for (int j = 1; j <= text2_size; j++) {
12                if (text1[i - 1] == text2[j - 1]) {
13                    dp[i][j] = 1 + dp[i - 1][j - 1];
14                } else {
15                    dp[i][j] = std::max(dp[i - 1][j], dp[i][j - 1]);
16                }
17            }
18        }
19
20        return dp[text1_size][text2_size];
21    }
22};