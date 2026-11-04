// Last updated: 11/3/2026, 9:32:52 PM
1class Solution {
2public:
3    vector<vector<int>> threeSum(vector<int>& nums) {
4        std::sort(nums.begin(), nums.end());
5        vector<vector<int>> res = {};
6        int size = nums.size();
7        for (int i = 0; i < size; i++) {
8            if (i > 0 && nums[i] == nums[i - 1]) {
9                continue;
10            }
11            int l = i + 1;
12            int r = size - 1;
13            while (l < r) {
14                int sum = nums[i] + nums[l] + nums[r];
15                if (sum < 0) {
16                    l++;
17                } else if (sum > 0) {
18                    r--;
19                } else {
20                    res.push_back({nums[i], nums[l], nums[r]});
21                    while (l < r && nums[l] == nums[l + 1]) {
22                        l++;
23                    }
24                    while (l < r && nums[l] == nums[r - 1]) {
25                        r--;
26                    }
27
28                    l++;
29                    r--;
30                }
31            }
32        }
33        return res;
34    }
35};