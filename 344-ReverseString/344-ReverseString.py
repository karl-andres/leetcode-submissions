# Last updated: 6/6/2026, 7:38:05 PM
1class Solution:
2    def reverseString(self, s: List[str]) -> None:
3        """
4        Do not return anything, modify s in-place instead.
5        """
6        length = len(s)
7        # assign pointers depending on whether or not its even or odd
8        if length % 2 == 0:
9            # even
10            l, r = (length // 2) - 1, (length // 2)
11        else:
12            # oddd
13            l, r = (length // 2), (length // 2)
14        
15        while l >= 0 and r < length:
16            s[l], s[r] = s[r], s[l]
17            l -= 1
18            r += 1