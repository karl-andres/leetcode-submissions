# Last updated: 9/29/2026, 1:18:13 PM
1"""
2abcabcbb
3   r
4 l
5"""
6
7class Solution:
8    def lengthOfLongestSubstring(self, s: str) -> int:
9        string_dupe = set()
10        l = 0
11        max_len = 0
12        for r in range(len(s)):
13            while s[r] in string_dupe:
14                string_dupe.remove(s[l])
15                l += 1
16            string_dupe.add(s[r])
17            max_len = max(max_len, r - l + 1)
18        return max_len