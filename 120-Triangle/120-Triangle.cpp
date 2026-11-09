// Last updated: 11/9/2026, 12:45:04 AM
1class Solution {
2public:
3    int minimumTotal(vector<vector<int>>& triangle) {
4        int triangle_size = triangle.size();
5
6        for (int i = triangle_size - 2; i >= 0; i--) {
7            for (int j = 0; j < triangle[i].size(); j++) {
8                triangle[i][j] = std::min(triangle[i + 1][j] + triangle[i][j], triangle[i + 1][j + 1] + triangle[i][j]);
9            }
10        }
11
12        return triangle[0][0];
13    }
14};