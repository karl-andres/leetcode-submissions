# Last updated: 5/10/2026, 4:55:42 PM
class Solution(object):
    def mergeAlternately(self, word1, word2):
        """
        :type word1: str
        :type word2: str
        :rtype: str
        """
        string = ""
        l = min(len(word1), len(word2))

        for i in range(l):
            string += word1[i] + word2[i]
        if len(word1) == len(word2):
            return string
        elif len(word1) < len(word2):
            return string + word2[l:]
        elif len(word2) < len(word1):
            return string + word1[l:]