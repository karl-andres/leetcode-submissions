# Last updated: 12/31/2026, 9:55:57 PM
1# The isBadVersion API is already defined for you.
2# def isBadVersion(version: int) -> bool:
3
4class Solution:
5    def firstBadVersion(self, n: int) -> int:
6        l, r = 1, n
7
8
9        while l < r:
10            mid = l + (r - l) // 2
11
12            if isBadVersion(mid):
13                r = mid
14            else:
15                l = mid + 1
16        
17        return l