# Last updated: 6/9/2026, 8:08:56 PM
1class Solution:
2    def isPalindrome(self, s: str) -> bool:
3        l = 0 
4        r = len(s) - 1
5
6        while l < r:
7            while l < r and not s[l].isalnum():
8                l += 1
9            while l < r and not s[r].isalnum():
10                r -= 1
11            
12            if not s[l].lower() == s[r].lower():
13                return False
14            
15            l += 1
16            r -= 1
17
18        return True