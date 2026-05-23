# Last updated: 5/22/2026, 11:20:54 PM
1class Solution:
2    def minEatingSpeed(self, piles: List[int], h: int) -> int:
3        max_k = max(piles)
4        min_k = 1
5        working_k = -1
6
7        while min_k <= max_k:
8            k = (min_k + max_k) // 2
9            hours = 0
10            for p in piles:
11                hours += (p + k - 1) // k
12            
13            if hours > h:
14                min_k = k + 1
15            else:
16                working_k = k
17                max_k = k - 1
18        
19        return working_k