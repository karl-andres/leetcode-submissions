// Last updated: 11/20/2026, 9:40:07 PM
1#include <cstddef>
2#include <iostream>
3#include <vector>
4#include <set>
5#include <string>
6#include <bit>
7#include <algorithm>
8
9class Solution {
10public:
11    std::vector<std::pair<int, int>> valid_arr;
12
13    int maxLength(std::vector<std::string>& arr) {
14        // filter input for invalid strings (str with dupe chars)
15        for (int s = 0; s < arr.size(); s++) {
16            int bit_mask = 0;
17            bool valid = true;
18            for (int c = 0; c < arr[s].size(); c++) {
19                // if inside mask, then invalid
20                if (bit_mask & (1 << (arr[s][c] - 'a'))) {
21                    valid = false;
22                    break;
23                } else {
24                    bit_mask |= (1 << (arr[s][c] - 'a'));
25                }
26            }
27            if (valid) {
28                valid_arr.push_back({bit_mask, (int)arr[s].size()});
29            }
30        }
31
32        return backtrack(0, 0, 0);
33
34    }
35    int backtrack(int idx, int mask, int currLength) {
36        if (idx >= valid_arr.size()) {
37            return currLength;
38        }
39        int take = 0, skip = 0;
40        // if no conflict, we can take the string
41        if (!(valid_arr[idx].first & mask)) {
42            int new_mask = valid_arr[idx].first | mask;
43            take = backtrack(idx + 1, new_mask, currLength + valid_arr[idx].second);
44        }
45
46        // skip the curr string regardless
47        skip = backtrack(idx + 1, mask, currLength);
48
49        return std::max(take, skip);
50    }
51};