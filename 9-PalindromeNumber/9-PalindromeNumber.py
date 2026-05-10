# Last updated: 5/10/2026, 5:01:03 PM
class Solution(object):
    def isPalindrome(self, x):
        """
        :type x: int
        :rtype: bool
        """
        str_x = str(x)
        rev = str_x[::-1]
        return rev == str_x