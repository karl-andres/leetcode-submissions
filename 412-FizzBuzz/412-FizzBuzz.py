# Last updated: 5/10/2026, 4:56:08 PM
class Solution(object):
    def fizzBuzz(self, n):
        """
        :type n: int
        :rtype: List[str]
        """
        ret = []
        for i in range(n):
            if ((i+1) % 3 == 0) and ((i+1) % 5 == 0):
                ret.append("FizzBuzz")
            elif (i+1) % 5 == 0:
                ret.append("Buzz")
            elif (i+1) % 3 == 0:
                ret.append("Fizz")
            else:
                ret.append(str(i+1))

        return ret
