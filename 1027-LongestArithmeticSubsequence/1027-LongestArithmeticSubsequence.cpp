// Last updated: 11/26/2026, 7:52:31 PM
1#include <vector>
2#include <unordered_map>
3#include <tuple>
4
5/*
6{1, 2, 2, 2, 2, 2, 2}
7*/
8
9class Solution {
10public:
11    int longestArithSeqLength(std::vector<int>& nums) {
12        int n = nums.size();
13        if (n <= 2) return n;
14
15        int longest = 2;
16        std::vector<std::unordered_map<int, int>> dp(n); // dp[idx][diff] = length
17
18        for (int i = 0; i < n; i++) {
19            for (int j = 0; j < i; j++) {
20                int diff = nums[i] - nums[j];
21                dp[i][diff] = dp[j].count(diff) ? dp[j][diff] + 1 : 2;
22                longest = std::max(longest, dp[i][diff]);
23            }
24        }
25
26        return longest;
27    }
28};