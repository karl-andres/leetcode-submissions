// Last updated: 11/9/2026, 4:41:08 PM
1// []
2// [false, false, false, false, false, fa]
3
4class Solution {
5public:
6    bool wordBreak(string s, vector<string>& wordDict) {
7        int s_size = s.size();
8        std::vector<bool> dp(s_size + 1, false);
9
10        dp[0] = true;
11
12        for (int i = 1; i <= s_size; i++) {
13            for (int d = 0; d < i; d++) {
14                if (dp[d]) {
15                    std::string word = s.substr(d, i - d);
16
17                    auto it = std::find(wordDict.begin(), wordDict.end(), word);
18
19                    if (it != wordDict.end()) {
20                        dp[i] = true;
21                        break;
22                    } else {
23                        continue;
24                    }
25                }
26            }
27        }
28
29        return dp[s_size];
30    }
31};