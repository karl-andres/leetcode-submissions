# Last updated: 5/10/2026, 4:55:49 PM
class Solution(object):
    def tupleSameProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        ret = 0
        pairs = {}
        for i in range(len(nums)):
            for j in range(1+i, len(nums)):
                product = nums[i] * nums[j]
                if product in pairs:
                    pairs[product] += 1
                else:
                    pairs[product] = 1
        num_pairs = list(pairs.values())

        for i in num_pairs:
            if i > 1:
                ret += i * (i - 1) * 4
        return ret
