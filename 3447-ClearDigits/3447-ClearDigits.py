# Last updated: 5/10/2026, 4:55:30 PM
class Solution(object):
    def clearDigits(self, s):
        """
        :type s: str
        :rtype: str
        """
        output = ""

        for i in s:
            if i.isalpha():
                output += i
            else:
                output = output[:-1]
        return output
