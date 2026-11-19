// Last updated: 11/19/2026, 3:19:24 PM
1// review
2
3#include <vector>
4#include <string>
5#include <string_view>
6
7class Solution {
8public:
9    std::vector<std::string> ambiguousCoordinates(string s) {
10        std::vector<std::string> res; 
11
12        std::string_view digits = std::string_view(s).substr(1, s.size() - 2);
13
14        for (size_t i = 1; i < digits.size(); ++i) {
15            std::vector<std::string> left = generateValidNumbers(digits.substr(0, i));
16            std::vector<std::string> right = generateValidNumbers(digits.substr(i));
17
18            // 3. Combine valid X and Y slices into final modified strings
19            for (const auto& l : left) {
20                for (const auto& r : right) {
21                    res.push_back("(" + l + ", " + r + ")");
22                }
23            }
24        }
25        return res;
26    }
27    std::vector<std::string> generateValidNumbers(std::string_view sv) {
28        std::vector<std::string> valid;
29        size_t n = sv.size();
30
31        if (n == 1 ||  sv.front() != '0') {
32            valid.emplace_back(sv);
33        }
34
35        if (sv.back() != '0') {
36            for (size_t i = 1; i < n; ++i) {
37                if (i > 1 && sv.front() == '0') break;
38
39                std::string num;
40                num.reserve(n + 1);
41                num.append(sv.substr(0, i));
42                num.push_back('.');
43                num.append(sv.substr(i));
44
45                valid.push_back(std::move(num));
46            }
47        }
48        return valid;
49    }
50};