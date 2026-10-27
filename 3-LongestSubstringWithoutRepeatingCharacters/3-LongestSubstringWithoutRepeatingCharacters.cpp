// Last updated: 10/27/2026, 7:15:59 PM
1class Solution {
2public:
3    int lengthOfLongestSubstring(string s) {
4
5        int mx = 0;
6        int l = 0;
7        set<char> seen = {};
8        for (int r = 0; r < s.size(); r++) {
9            while (seen.count(s[r])) {
10                seen.erase(s[l]);
11                l += 1;
12            }
13            seen.insert(s[r]);
14            mx = max(mx, r - l + 1);
15        }
16
17        return mx;
18    }
19};