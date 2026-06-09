# Last updated: 6/8/2026, 8:41:16 PM
1class Solution:
2    def isPalindrome(self, s: str) -> bool:
3        stack = []
4        for c in s:
5            if c.isalnum():
6                stack.append(c.lower())
7        
8        return stack[::-1] == stack