# Last updated: 6/9/2026, 2:15:39 PM
1class Solution:
2    def longestPalindrome(self, s: str) -> str:
3        longest = ""
4        lenLongest = 0
5        for i in range(len(s)):
6            # odd
7            l, r = i, i
8            while l >= 0 and r < len(s) and s[l] == s[r]:
9                if r - l + 1 > lenLongest:
10                    lenLongest = r - l + 1
11                    longest = s[l:r + 1]
12                l -= 1
13                r += 1
14            # even
15            l, r = i, i + 1
16            while l >= 0 and r < len(s) and s[l] == s[r]:
17                if r - l + 1 > lenLongest:
18                    lenLongest = r - l + 1
19                    longest = s[l:r + 1]
20                l -= 1
21                r += 1
22        
23        return longest