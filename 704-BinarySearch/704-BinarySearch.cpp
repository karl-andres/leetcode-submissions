// Last updated: 11/7/2026, 11:18:23 PM
1class Solution {
2public:
3    int search(vector<int>& nums, int target) {
4        int l = 0, r = nums.size() - 1;
5
6        while (l <= r) {
7            int mid = l + (r - l) / 2;
8
9            if (nums[mid] < target) {
10                l = mid + 1;
11            } else if (nums[mid] > target) {
12                r = mid - 1;
13            } else {
14                return mid;
15            }
16        }
17
18        return -1;
19    }
20};