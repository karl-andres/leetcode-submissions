# Last updated: 5/10/2026, 4:55:51 PM
class Solution(object):
    def tribonacci(self, n):
        """
        :type n: int
        :rtype: int
        """
        t_0 = 0
        t_1 = 1
        t_2 = 1
        if n < 1:
            return 0
        if n < 3:
            return 1
        for _ in range(4, n+1):
            succeeding_t = t_0 + t_1 + t_2
            t_0 = t_1
            t_1 = t_2
            t_2 = succeeding_t
        return t_0 + t_1 + t_2