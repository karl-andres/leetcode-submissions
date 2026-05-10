# Last updated: 5/10/2026, 4:56:01 PM
class Solution(object):
    def checkInclusion(self, s1, s2):
        """
        :type s1: str
        :type s2: str
        :rtype: bool
        """
        if len(s1) > len(s2):
            return False

        s1Freq = {}
        s2Freq = {}

        for c in s1:
            if c in s1Freq:
                s1Freq[c] += 1
            else:
                s1Freq[c] = 1
        
        for i in range(len(s1) - 1):
            if s2[i] in s2Freq:
                s2Freq[s2[i]] += 1
            else:
                s2Freq[s2[i]] = 1

        l = 0
        for r in range(len(s1) - 1, len(s2)):
            if s2[r] in s2Freq:
                s2Freq[s2[r]] += 1
            else:
                s2Freq[s2[r]] = 1
            
            if s1Freq == s2Freq:
                return True

            s2Freq[s2[l]] -= 1
            if s2Freq[s2[l]] == 0:
                del s2Freq[s2[l]]
            l += 1 

        return False