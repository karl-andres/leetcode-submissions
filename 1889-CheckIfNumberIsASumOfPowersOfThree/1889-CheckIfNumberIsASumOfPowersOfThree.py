# Last updated: 5/10/2026, 4:55:43 PM
class Solution(object):
    def checkPowersOfThree(self, n):
        """
        :type n: int
        :rtype: bool
        """
        string_builder = ""

        while n > 0:
            temp = n % 3
            n = n // 3
            string_builder += str(temp)

        for c in string_builder:
            if int(c) > 1:
                return False
        return True