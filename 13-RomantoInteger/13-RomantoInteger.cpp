// Last updated: 11/12/2026, 12:13:36 PM
1#include <unordered_map>
2
3class Solution {
4public:
5    int romanToInt(string s) {
6        std::unordered_map<char, int> rom_to_int = {{'I', 1}, {'V', 5}, {'X', 10}, {'L', 50}, {'C', 100}, {'D', 500}, {'M', 1000}};
7
8        int res = 0;
9
10        for (int i = s.size() - 1; i >= 0; i--) {
11            int curr_num = rom_to_int[s[i]];
12
13            // if curr num is less than the prev num, then we subtract
14            if ((i < (s.size() - 1)) && curr_num < rom_to_int[s[i + 1]]) {
15                res -= curr_num;
16            } else {
17                res += curr_num;
18            }
19        }
20
21        return res;
22    }
23};