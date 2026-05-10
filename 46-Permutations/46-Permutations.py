# Last updated: 5/10/2026, 5:00:54 PM
"""
[1,2,3]

"""

class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        def backtrack(i):
            if i == len(nums):
                res.append(nums.copy())
                return

            for curr_idx in range(i, len(nums)):
                nums[curr_idx], nums[i] = nums[i], nums[curr_idx]
                backtrack(i + 1)
                nums[curr_idx], nums[i] = nums[i], nums[curr_idx]
        
        backtrack(0)
        return res