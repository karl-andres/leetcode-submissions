# Last updated: 5/10/2026, 4:55:39 PM
class Solution(object):
    def removeOccurrences(self, s, part):
        """
        :type s: str
        :type part: str
        :rtype: str
        """
     
        while part in s:
            s=s.replace(part, '', 1)

        return s


        '''
        aabababa
        ababa
        ba

        aabababa
        ababa
        ba
        '''