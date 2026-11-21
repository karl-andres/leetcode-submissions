// Last updated: 11/20/2026, 8:01:14 PM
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
14        for (int i = 1; i < digits.size(); i++) {
15            std::vector<std::string> left = generateValidNumbers(digits.substr(0, i));
16            std::vector<std::string> right = generateValidNumbers(digits.substr(i));
17
18            for (const auto& l : left) {
19                for (const auto& r : right) {
20                    res.push_back("(" + l + ", " + r + ")");
21                }
22            }
23        }
24
25        return res;
26    }
27
28    std::vector<std::string> generateValidNumbers(std::string_view sv) {
29        std::vector<std::string> valid;
30        size_t n = sv.size();
31
32        if (n == 1 || sv.front() != '0') {
33            valid.emplace_back(sv);
34        }
35
36        if (sv.back() != '0') {
37            for (size_t i = 1; i < n; i++) {
38                if (i > 1 && sv.front() == '0') break;
39
40                std::string num;
41                num.reserve(n + 1);
42                num.append(sv.substr(0, i));
43                num.push_back('.');
44                num.append(sv.substr(i));
45
46                valid.push_back(std::move(num));
47            }
48        }
49        return valid;
50    }
51};