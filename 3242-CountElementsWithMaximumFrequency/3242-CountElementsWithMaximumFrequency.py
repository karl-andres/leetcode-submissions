# Last updated: 5/10/2026, 4:55:35 PM
class Solution(object):
    def maxFrequencyElements(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        freq = {}
        max_f = 0
        res = 0

        for num in nums:
            freq[num] = freq.get(num, 0) + 1
            if freq[num] > max_f:
                max_f = freq[num]
                res = max_f
            elif freq[num] == max_f:
                res += max_f
        return res