// Last updated: 11/6/2026, 3:54:51 PM
1class Solution {
2public:
3    int minSubArrayLen(int target, vector<int>& nums) {
4        int minimum = 100000000;
5        int l = 0;
6        int curr_sum = 0;
7        for (int r = 0; r < nums.size(); r++) {
8            curr_sum += nums[r];
9            while (curr_sum >= target && l <= r) {
10                minimum = min(minimum, r - l + 1);
11                curr_sum -= nums[l];
12                l += 1;
13            }
14        }
15
16        if (minimum == 100000000) {
17            return 0;
18        } else {
19            return minimum;
20        }
21    }
22};