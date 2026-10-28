// Last updated: 10/27/2026, 11:05:23 PM
1class Solution {
2public:
3    bool isAnagram(string s, string t) {
4        unordered_map<char, int> freq_map_s = {};
5        unordered_map<char, int> freq_map_tit = {};
6
7        // freq of s
8        for (int i = 0; i < s.size(); i++) {
9            if (freq_map_s.count(s[i])) {
10                freq_map_s[s[i]]++;
11            } else {
12                freq_map_s[s[i]] = 1;
13            }
14        }
15
16        // freq of t
17        for (int i = 0; i < t.size(); i++) {
18            if (freq_map_tit.count(t[i])) {
19                freq_map_tit[t[i]]++;
20            } else {
21                freq_map_tit[t[i]] = 1;
22            }
23        }
24        return freq_map_s == freq_map_tit;
25    }
26};