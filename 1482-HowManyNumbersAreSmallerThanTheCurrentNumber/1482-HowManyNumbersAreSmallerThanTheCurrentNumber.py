# Last updated: 5/10/2026, 4:55:46 PM
class Solution(object):
    def smallerNumbersThanCurrent(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        #Create a sorted set of the array and init hasmap
        temp = sorted(nums)
        hm = {}
        ret = []
        #enumrate through sorted set
        for i, num in enumerate(temp):
            #if number is not in map, add num to map as key and index as its value
            if num not in hm:
                hm[num] = i
        for i in nums:
            ret.append(hm[i])
        return ret