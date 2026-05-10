# Last updated: 5/10/2026, 4:55:31 PM
class Solution(object):
    def maxFreqSum(self, s):
        """
        :type s: str
        :rtype: int
        """
        vowel = {'a' : 0, 'e' : 0, 'i' : 0, 'o' : 0, 'u' : 0 }
        consonant = {}
        max_freq_c = 0
        max_freq_v = 0

        for c in s:
            if c in vowel:
                vowel[c] += 1
            elif (c not in vowel) and (c not in consonant):
                consonant[c] = 1
            else:
                consonant[c] += 1

        if consonant.values():
            max_freq_c = max(consonant.values())
        if vowel.values():
            max_freq_v = max(vowel.values())

        return max_freq_c + max_freq_v