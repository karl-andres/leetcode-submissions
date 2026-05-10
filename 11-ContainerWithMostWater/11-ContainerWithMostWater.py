# Last updated: 5/10/2026, 5:01:02 PM
class Solution(object):
    def maxArea(self, height):
        """
        :type height: List[int]
        :rtype: int
        """
        l = 0
        r = len(height) - 1
        maxWater = 0

        while l < r:
            amount = (r-l) * min(height[l], height[r])
            if amount > maxWater:
                maxWater = amount

            if height[l] < height[r]:
                l += 1
            elif height[r] < height[l]:
                r -= 1
            else:
                l += 1
                r -= 1
        return maxWater
        