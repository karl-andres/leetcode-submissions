# Last updated: 5/10/2026, 4:55:42 PM
class Solution(object):
    def areAlmostEqual(self, s1, s2):
        """
        :type s1: str
        :type s2: str
        :rtype: bool
        """
        if s1 == s2:
            return True

        mismatch_counter = 0
        si = []
        for i in range(len(s1)):
            if s1[i] != s2[i]:
                mismatch_counter += 1
                si.append(i)
        if mismatch_counter == 2 and s1[si[0]] == s2[si[1]]  and s1[si[1]] == s2[si[0]]:
            return True
        else:
            return False