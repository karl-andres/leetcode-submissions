# Last updated: 5/10/2026, 4:56:03 PM
"""
[1,1,1]

[1,2,3]

[1,3,6]



"""

class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefixSum = 0
        targets = {}
        res = 0

        for num in nums:
            prefixSum += num
            if prefixSum == k:
                res += 1
            if prefixSum - k in targets:
                res += targets[prefixSum - k]
            
            if prefixSum in targets:
                targets[prefixSum] += 1
            else:
                targets[prefixSum] = 1
        return res