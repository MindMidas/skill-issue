# 123. Best Time to Buy and Sell Stock III
# Problem: https://leetcode.com/problems/best-time-to-buy-and-sell-stock-iii/
# Submitted: 2026-12-07 18:27 EST
# Intuition: Track the best balance after each of two buys and two sells.
# Approach: Update four transaction states for every price and return the second sell profit.
# Complexity: O(n) time and O(1) extra space.

class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        buy1 = buy2 = -prices[0]
        sell1 = sell2 = 0
        for price in prices:
            buy1 = max(buy1, -price)
            sell1 = max(sell1, price + buy1)
            buy2 = max(buy2, sell1 - price)
            sell2 = max(sell2, buy2 + price)
        return sell2
