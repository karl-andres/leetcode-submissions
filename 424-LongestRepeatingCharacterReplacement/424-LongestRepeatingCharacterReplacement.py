# Last updated: 5/10/2026, 4:56:07 PM
class Solution(object):
    def characterReplacement(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        l = 0
        freq = {}
        max_freq = 0
        res = 0
        for r in range(len(s)):  
            if s[r] in freq:
                freq[s[r]] += 1
            else:
                freq[s[r]] = 1
            max_freq = max(freq.values())
            while (r - l + 1 - max_freq) > k:
                freq[s[l]] -= 1
                l += 1
            res = max(res, r - l + 1)
        return res