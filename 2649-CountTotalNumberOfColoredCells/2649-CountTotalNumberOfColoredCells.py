# Last updated: 5/10/2026, 4:55:37 PM
class Solution(object):
    def coloredCells(self, n):
        """
        :type n: int
        :rtype: int
        """
        #Manhattan Distance
        return (n**2+(n-1)**2)