class Solution:
    def maxProfit(self, prices):
        left = prices[0]
        minimum = float("inf")
        maxProfit = 0
        for right in prices:
            if right < minimum:
                minimum = right
            profit = right - minimum
            maxProfit = max(profit, maxProfit)
        return maxProfit
                