# Last updated: 9/10/2026, 6:54:56 PM
1class Solution:
2    def longestConsecutive(self, nums: List[int]) -> int:
3        sett = set(nums)
4        longest = 0
5
6        for num in sett:
7            if num - 1 not in sett:
8                length = 1
9                while (num + length) in sett:
10                    length += 1
11                longest = max(length, longest)
12        return longest