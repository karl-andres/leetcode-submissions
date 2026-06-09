# Last updated: 6/9/2026, 1:37:15 PM
1class Solution:
2    def maxProfit(self, prices: List[int]) -> int:
3        best = 0
4        lowest_buy = prices[0]
5        for i in range(1, len(prices)):
6            if prices[i] < lowest_buy:
7                lowest_buy = prices[i]
8                continue
9            profit = prices[i] - lowest_buy
10            best = max(best, profit)
11        
12        return best