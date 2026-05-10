# Last updated: 5/10/2026, 4:55:41 PM
class Solution(object):
    def maxAscendingSum(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        max_sum = 0
        temp_sum = nums[0]
        for i in range(1, len(nums)):
            if nums[i] > nums[i-1]:
                temp_sum += nums[i]
                if temp_sum > max_sum:
                    max_sum = temp_sum
            else:
                temp_sum = nums[i]
        if max_sum == 0:
            return max(nums)
        else:
            return max(max_sum, max(nums))