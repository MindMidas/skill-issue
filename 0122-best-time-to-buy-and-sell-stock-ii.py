# 122. Best Time to Buy and Sell Stock II
# Problem: https://leetcode.com/problems/best-time-to-buy-and-sell-stock-ii/
# Submitted: 2026-12-07 17:58 EST
# Intuition: Every positive daily increase can contribute to unlimited-transaction profit.
# Approach: Sum the positive differences between consecutive prices.
# Complexity: O(n) time and O(1) extra space.

class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        profit = 0
        for i in range(1, len(prices)):
            best = max(0, prices[i] - prices[i - 1])
            profit += best
        return profit
