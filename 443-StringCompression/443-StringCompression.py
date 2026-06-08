# Last updated: 6/7/2026, 9:40:16 PM
1# ["a","a","b","b","c","c","c"]
2#   
3class Solution:
4    def compress(self, chars: List[str]) -> int:
5        i = 0
6        ans = 0
7        while i < len(chars):
8            char = chars[i]
9            count = 0
10            while i < len(chars) and chars[i] == char:
11                count += 1
12                i += 1
13            
14            if count == 1:
15                chars[ans] = char
16                ans += 1
17            else:
18                chars[ans] = char
19                ans += 1
20                str_count = str(count)
21                for dig in str_count:
22                    chars[ans] = dig
23                    ans += 1
24        
25        return ans