// Last updated: 11/11/2026, 12:38:24 AM
1class Solution {
2public:
3    int singleNumber(vector<int>& nums) {
4        int res = 0;
5        for (int num : nums) {
6            res ^= num;
7        }
8        return res;
9    }
10};