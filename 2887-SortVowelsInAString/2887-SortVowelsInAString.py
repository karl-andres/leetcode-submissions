# Last updated: 5/10/2026, 4:55:37 PM
class Solution(object):
    def sortVowels(self, s):
        """
        :type s: str
        :rtype: str
        """
        # store the string
        #for i in range()

        #stored indexs of vowels

        #put vowels in order 

        #set vowels to index
        # what is this guy yapping about holy shit just type out the code        
        """       
        vowels = ''
        for c in s:
            if c is in "aeiouAEIOU":
                vowels.join(c)

        vowels = ''.join(sorted(vowels))


        if vowels == '':
            return s"""
        
        ret=''
        vowels=[]

        for c in s:
            if c.lower() in 'aeiou':
                vowels.append(c)
        
        vowels.sort()
        index=0
        for c in s:
            if c.lower() in 'aeiou':
                ret+=vowels[index]
                index+=1
            else:
                ret+=c
        
        return ret       
        
        