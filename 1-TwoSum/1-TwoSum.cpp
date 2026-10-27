// Last updated: 10/27/2026, 5:12:18 PM
1// include all STL and make std prefix optional
2#include <bits/stdc++.h> 
3using namespace std;  
4
5class Solution {
6public:
7    vector<int> twoSum(vector<int>& nums, int target) {
8        
9        // initialize map
10        unordered_map<int,int> val_to_ind;
11
12        // iterate through vector and find complement
13        for (int i = 0; i < nums.size(); i++) {
14            int complement = target - nums[i];
15            if (val_to_ind.contains(complement)) {
16                return {val_to_ind[complement], i};
17            }
18            val_to_ind[nums[i]] = i;
19        }
20        return {};
21    }
22};