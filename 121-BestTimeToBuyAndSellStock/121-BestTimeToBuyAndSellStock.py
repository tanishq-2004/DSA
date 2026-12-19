# Last updated: 12/20/2026, 2:20:18 AM
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = 0
        r =  1
        max_profit = 0

        for r in range(len(prices)):
            if prices[r] > prices[l]:
                profit = prices[r] - prices[l]
                max_profit = max(max_profit , profit)
            elif prices[r] < prices[l]:
                l = r
        return max_profit
