// Last updated: 11/4/2026, 10:09:21 PM
1class Solution {
2public:
3    int maxProfit(vector<int>& prices) {
4        int l = 0;
5        int mx = 0;
6        for (int r = 0; r < prices.size(); r++) {
7            if (prices[r] < prices[l]) {
8                l = r;
9                continue;
10            }
11            int curr_price = prices[r] - prices[l];
12
13            mx = max(curr_price, mx);
14        }
15        return mx;
16    }
17};