# Last updated: 5/10/2026, 4:55:36 PM
class Solution(object):
    def findMissingAndRepeatedValues(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: List[int]
        """
        count = {}
        max_num = len(grid) ** 2
        ret = [0,0]

        for i in range(max_num):
            count[i+1] = 0

        for i in range(len(grid)):
            for j in range(len(grid)):
                count[grid[i][j]] += 1

        values = list(count.values())
        for i in range(len(values)):
            if values[i] > 1:
                ret[0] = i+1
            elif values[i] == 0:
                ret[1] = i+1

        return ret
