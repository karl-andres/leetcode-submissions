# Last updated: 5/10/2026, 4:55:53 PM
class Solution(object):
    def fib(self, n):
        """
        :type n: int
        :rtype: int
        """
        n0 = 0
        n1 = 1
        succeeding_n = 0
        if n < 1:
            return 0
        if n < 2:
            return 1
        for _ in range(3, n+1):
            succeeding_n = n0 + n1
            n0 = n1
            n1 = succeeding_n
        return n0 + n1
            
