# Last updated: 6/10/2026, 8:52:29 PM
1class Solution:
2    def findLengthOfLCIS(self, nums: List[int]) -> int:
3        res = 0
4        longest = 0
5
6        for i in range(len(nums)):
7            if i == 0 or nums[i] <= nums[i - 1]:
8                longest = 1
9            else:
10                longest += 1
11            
12            res = max(longest, res)
13        
14        return res