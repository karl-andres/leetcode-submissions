// Last updated: 11/6/2026, 3:56:07 PM
1class Solution {
2public:
3    int minSubArrayLen(int target, vector<int>& nums) {
4        int minimum = 100000000;
5        int l = 0;
6        int curr_sum = 0;
7        int size = nums.size();
8        for (int r = 0; r < size; r++) {
9            curr_sum += nums[r];
10            while (curr_sum >= target && l <= r) {
11                minimum = min(minimum, r - l + 1);
12                curr_sum -= nums[l];
13                l += 1;
14            }
15        }
16
17        if (minimum == 100000000) {
18            return 0;
19        } else {
20            return minimum;
21        }
22    }
23};