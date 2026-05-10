# Last updated: 5/10/2026, 4:55:44 PM
class Solution(object):
    def check(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        break_point = 0
        for i in range(1, len(nums)):
            if nums[i] < nums[i-1]:
                break_point += 1
        if break_point <= 1:
            if break_point == 0 and nums[-1] >= nums[0]:
                return True
            elif nums[-1] <= nums[0]: 
                return True
        return False
