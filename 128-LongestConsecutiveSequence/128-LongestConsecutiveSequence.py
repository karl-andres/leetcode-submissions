# Last updated: 9/10/2026, 6:50:48 PM
1class Solution:
2    def longestConsecutive(self, nums: List[int]) -> int:
3        if not nums:
4            return 0
5        nums_set = set(nums)
6        longest = 1
7        for num in nums_set:
8            if (num - 1) in nums_set:
9                continue
10            curr_count = 1
11            curr_num = num
12            while curr_num + 1 in nums_set:
13                curr_count += 1
14                curr_num += 1
15            longest = max(longest, curr_count)
16        
17        return longest