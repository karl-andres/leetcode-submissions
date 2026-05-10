# Last updated: 5/10/2026, 4:56:16 PM
class Solution(object):
    def containsDuplicate(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        duplicate_list = {}
        for i in range(len(nums)):
            if nums[i] in duplicate_list:
                return True
            else:
                duplicate_list[nums[i]] = 1
        return False
        