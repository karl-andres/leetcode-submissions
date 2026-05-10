# Last updated: 5/10/2026, 5:00:58 PM
class Solution(object):
    def removeDuplicates(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        placeholder = 0
        for i in range(1, len(nums)):
            if nums[i] != nums[placeholder]:
                placeholder += 1
                nums[placeholder] = nums[i]
        return placeholder + 1