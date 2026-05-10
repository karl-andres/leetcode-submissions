# Last updated: 5/10/2026, 4:56:10 PM
# The guess API is already defined for you.
# @param num, your guess
# @return -1 if num is higher than the picked number
#          1 if num is lower than the picked number
#          otherwise return 0
# def guess(num):

class Solution(object):
    def guessNumber(self, n):
        """
        :type n: int
        :rtype: int
        """
        

        low_index=1
        high_index=n

        
        while low_index<=high_index:
            guess_index=low_index+(high_index-low_index)/2
            result=guess(guess_index)

            if result==0:
                return guess_index

            if result==-1: #too high
                high_index=guess_index-1
            if result==1: #too low
                low_index=guess_index+1





