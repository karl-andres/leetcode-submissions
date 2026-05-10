# Last updated: 5/10/2026, 4:55:48 PM
class Solution(object):
    def minTimeToVisitAllPoints(self, points):
        """
        :type points: List[List[int]]
        :rtype: int
        """
        #Result counter
        ret = 0
        #Store the x and y coordinates
        x1, y1 = points.pop()

        #While loop runs indefinetly until there are no more points
        while points:
            #Assign second value of points
            x2, y2 = points.pop()
            #The maximum difference between the x or y points is the minimum time
            ret += max(abs(x2-x1), abs(y2-y1))
            x1, y1 = x2, y2
        return ret