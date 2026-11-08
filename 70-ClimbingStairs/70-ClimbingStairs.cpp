// Last updated: 11/8/2026, 5:02:17 PM
1class Solution {
2public:
3    int climbStairs(int n) {
4        if (n == 1) {
5            return n;
6        }
7        // base cases
8        int prev_prev = 1;
9        int prev = 2;
10
11        for (int i = 3; i <= n; i++) {
12            int curr = prev_prev + prev;
13            prev_prev = prev;
14            prev = curr;
15        }
16        return prev;
17    }
18};