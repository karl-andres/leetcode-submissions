// Last updated: 10/27/2026, 5:11:04 PM
1#include <bits/stdc++.h> 
2using namespace std;  
3
4class Solution {
5public:
6    vector<int> twoSum(vector<int>& nums, int target) {
7        unordered_map<int,int> val_to_ind;
8        for (int i = 0; i < nums.size(); i++) {
9            int complement = target - nums[i];
10            if (val_to_ind.contains(complement)) {
11                return {val_to_ind[complement], i};
12            }
13            val_to_ind[nums[i]] = i;
14        }
15        return {};
16    }
17};