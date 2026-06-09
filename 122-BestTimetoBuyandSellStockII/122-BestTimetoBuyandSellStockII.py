# Last updated: 6/9/2026, 2:02:09 PM
1class Solution:
2    def maxProfit(self, prices: List[int]) -> int:
3        lowest_buy = prices[0]
4        profit = 0
5
6        for i in range(1, len(prices)):
7            if lowest_buy >= prices[i]:
8                lowest_buy = prices[i]
9                continue
10            profit += prices[i] - lowest_buy
11            lowest_buy = prices[i]
12        
13        return profit