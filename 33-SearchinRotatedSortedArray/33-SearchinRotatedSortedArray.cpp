// Last updated: 11/7/2026, 11:58:39 PM
1// [1,2,3,4]
2// [4,1,2,3]
3
4class Solution {
5public:
6    int search(vector<int>& nums, int target) {
7        int l = 0, r = nums.size() - 1;
8
9        while (l <= r) {
10            int mid = l + (r - l) / 2;
11            if (nums[mid] == target) return mid;
12
13            if (nums[l] <= nums[mid]) {
14                if (nums[l] <= target && target <= nums[mid]) {
15                    r = mid - 1;
16                } else {
17                    l = mid + 1;
18                }
19            } else if (nums[mid] <= nums[r]) {
20                if (nums[mid] <= target && target <= nums[r]) {
21                    l = mid + 1;
22                } else {
23                    r = mid - 1;
24                }
25            }
26        }
27        return -1;
28    }
29};