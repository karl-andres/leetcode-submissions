# Last updated: 5/10/2026, 5:00:45 PM
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        nums_set = set(nums)
        longest = 1
        for num in nums_set:
            if (num - 1) in nums_set:
                continue
            curr_count = 1
            curr_num = num
            while curr_num + 1 in nums_set:
                curr_count += 1
                curr_num += 1
            longest = max(longest, curr_count)
        
        return longest