// Last updated: 11/21/2026, 9:13:28 PM
1#include <string>
2#include <vector>
3
4class CombinationIterator {
5    std::string chars;
6    int len;
7    std::vector<std::string> combos;
8    size_t idx = 0;
9
10    void generate(int start, std::string& cur) {
11        if ((int)cur.size() == len) {
12            combos.push_back(cur);
13            return;
14        }
15        for (int i = start; i < (int)chars.size(); ++i) {
16            cur.push_back(chars[i]);
17            generate(i + 1, cur);
18            cur.pop_back();
19        }
20    }
21
22public:
23    CombinationIterator(std::string characters, int combinationLength)
24        : chars(characters), len(combinationLength) {
25        std::string cur;
26        generate(0, cur);
27    }
28
29    std::string next() { return combos[idx++]; }
30    bool hasNext() { return idx < combos.size(); }
31};