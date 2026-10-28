// Last updated: 10/27/2026, 8:00:46 PM
1class Solution {
2public:
3    int romanToInt(string s) {
4        unordered_map<char, int> rom_to_int = {{'I', 1}, {'V', 5}, {'X', 10}, {'L', 50}, {'C', 100}, {'D', 500}, {'M', 1000}};
5        int total = rom_to_int[s[s.size() - 1]];
6        for (int i = s.size() - 2; i >= 0; i--) {
7            int curr_char_val = rom_to_int[s[i]];
8            int prev_char_val = rom_to_int[s[i + 1]];
9            if (curr_char_val >= prev_char_val) {
10                total += curr_char_val;
11            } else {
12                total -= curr_char_val;
13            }
14
15        }
16        return total;
17    }
18};