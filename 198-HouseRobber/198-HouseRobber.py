# Last updated: 10/9/2026, 11:49:02 PM
1"""
2[2,7,9,3,1]
3[2,7,11,10,12]
4"""
5
6class Solution:
7    def rob(self, nums: list[int]) -> int:
8        if len(nums) == 1:
9            return nums[0]
10        # dp = [0] * len(nums)
11        # dp[0] = nums[0]
12        # dp[1] = nums[1]
13        prev_money = 0
14        prev_prev_money = 0
15        for i in range(len(nums)):
16            curr = max(prev_money, nums[i] + prev_prev_money)
17            prev_prev_money = prev_money
18            prev_money = curr
19        
20        return max(prev_prev_money, prev_money)