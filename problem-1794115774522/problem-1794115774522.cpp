// Last updated: 11/8/2026, 12:29:34 AM
1#include <vector>
2#include <algorithm>
3
4class Solution {
5public:
6    int findKthLargest(vector<int>& nums, int k) {
7        make_heap(nums.begin(), nums.end());
8        int res = 0;
9        for (int i = 0; i < k; i++) {
10            res = nums.front();
11
12            pop_heap(nums.begin(), nums.end());
13            nums.pop_back();
14        }
15
16        return res;
17    }
18};