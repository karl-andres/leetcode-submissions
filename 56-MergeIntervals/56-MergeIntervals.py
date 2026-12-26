# Last updated: 12/25/2026, 7:59:28 PM
1# [1,100],[2,3]
2# [1,100],[2,101]
3# [1,100],[101,102]
4# earliest = 1, latest = 100
5# the update. if proceeding first index is less than or equal preceding last index, then we go into a situation where we compare the last indices
6# if last index of proceeding is grater that that is part of new merged, otherwise it's the other one
7class Solution:
8    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
9        intervals.sort()
10        res = [intervals[0]]
11        for start, end in intervals[1:]:
12            prev_start, prev_end = res[-1]
13            
14            # overlap
15            if prev_end >= start:
16                res[-1][1] = max(prev_end, end)
17            else:
18                res.append([start, end])    # no overlap
19        return res