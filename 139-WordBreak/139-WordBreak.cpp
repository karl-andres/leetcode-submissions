// Last updated: 11/9/2026, 4:41:25 PM
1// []
2// [false, false, false, false, false, fa]
3
4// review
5
6class Solution {
7public:
8    bool wordBreak(string s, vector<string>& wordDict) {
9        int s_size = s.size();
10        std::vector<bool> dp(s_size + 1, false);
11
12        dp[0] = true;
13
14        for (int i = 1; i <= s_size; i++) {
15            for (int d = 0; d < i; d++) {
16                if (dp[d]) {
17                    std::string word = s.substr(d, i - d);
18
19                    auto it = std::find(wordDict.begin(), wordDict.end(), word);
20
21                    if (it != wordDict.end()) {
22                        dp[i] = true;
23                        break;
24                    } else {
25                        continue;
26                    }
27                }
28            }
29        }
30
31        return dp[s_size];
32    }
33};