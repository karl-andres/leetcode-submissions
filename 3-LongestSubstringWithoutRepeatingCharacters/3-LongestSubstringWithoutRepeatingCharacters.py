# Last updated: 6/8/2026, 11:00:34 PM
1class Solution:
2    def lengthOfLongestSubstring(self, s: str) -> int:
3        l = 0
4        dupe_check = set()
5        best = 0
6        for r in range(len(s)):
7            while s[r] in dupe_check:
8                dupe_check.remove(s[l])
9                l += 1
10            dupe_check.add(s[r])
11            best = max(best, r - l + 1)
12        return best