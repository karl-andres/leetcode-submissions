// Last updated: 11/12/2026, 1:06:47 PM
1class Solution {
2public:
3    int longestMonotonicSubarray(vector<int>& nums) {
4        int mx = 1;
5        int up = 1;
6        int down = 1;
7        for (int i = 1; i < nums.size(); i++) {
8            if (nums[i] > nums[i - 1]) {
9                down = 1;
10                up++;
11                mx = max(mx, up);
12            } else if (nums[i] < nums[i - 1]) {
13                up = 1;
14                down++;
15                mx = max(mx, down);
16            } else {
17                up = 1;
18                down = 1;
19            }
20        }
21
22        return mx;
23    }
24};