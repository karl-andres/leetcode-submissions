// Last updated: 11/8/2026, 7:55:11 PM
1class Solution {
2public:
3    int rob(vector<int>& nums) {
4        int size = nums.size();
5        if (size == 1) {
6            return nums[0];
7        }
8        
9        int prev, prev_prev;
10        prev = 0;
11        prev_prev = 0;
12
13        for (int i = 0; i < size; i++) {
14            int curr = std::max(nums[i] + prev_prev, prev);
15            prev_prev = prev;
16            prev = curr;
17        }
18
19        return std::max(prev_prev, prev);
20    }
21};