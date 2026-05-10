# Last updated: 5/10/2026, 4:56:05 PM
from collections import Counter

class Solution:
    def findPairs(self, nums: List[int], k: int) -> int:
        if k == 0:
            freq = Counter(nums)
            return sum(v > 1 for v in freq.values())
        s = set(nums)
        return sum(1 for x in s if x + k in s)