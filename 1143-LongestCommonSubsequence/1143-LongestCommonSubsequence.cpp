// Last updated: 11/11/2026, 1:38:10 AM
1// redid to see if i coudl solve agian
2
3class Solution {
4public:
5    int longestCommonSubsequence(string text1, string text2) {
6        std::vector<vector<int>> dp(text1.size() + 1, vector<int>(text2.size() + 1));
7
8        for (int i = 1; i <= text1.size(); i++) {
9            for (int j = 1; j <= text2.size(); j++) {
10                int text1_idx = i - 1;
11                int text2_idx = j - 1;
12
13                if (text1[text1_idx] == text2[text2_idx]) {
14                    dp[i][j] = dp[i - 1][j - 1] + 1;
15                } else {
16                    dp[i][j] = std::max(dp[i - 1][j], dp[i][j - 1]);
17                }
18            }
19        }
20
21        return dp[text1.size()][text2.size()];
22    }
23};