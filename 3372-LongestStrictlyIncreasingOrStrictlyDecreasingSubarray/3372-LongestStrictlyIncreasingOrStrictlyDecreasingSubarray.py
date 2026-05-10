# Last updated: 5/10/2026, 4:55:34 PM
class Solution(object):
    def longestMonotonicSubarray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        maxInc = 1
        maxDec= 1
        tempIncLength = 1
        tempDecLength = 1

        for i in range(1, len(nums)):

            if nums[i] > nums[i-1]:
                tempDecLength = 1
                tempIncLength += 1
            elif nums[i] < nums[i-1]:
                tempIncLength = 1
                tempDecLength += 1
            else:
                tempIncLength = 1
                tempDecLength = 1

            if tempIncLength > maxInc:
                maxInc = tempIncLength
            elif tempDecLength > maxDec:
                maxDec = tempDecLength

        if max(maxDec, maxInc) == 0:
            return 1
        else:
            return max(maxDec, maxInc)
