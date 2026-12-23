# 1518. Water Bottles
# Problem: https://leetcode.com/problems/water-bottles/
# Submitted: 2026-12-23 11:10 EST
# Intuition: Every batch of exchanges creates new empty bottles after drinking.
# Approach: Use quotient for exchanged bottles and remainder for leftover empties until no exchange remains.
# Complexity: O(log(numBottles)) time and O(1) space for numExchange >= 2.

class Solution:
    def numWaterBottles(self, numBottles: int, numExchange: int) -> int:
        total = numBottles
        empty = numBottles
        while empty >= numExchange:
            full = empty // numExchange
            leftover = empty % numExchange
            empty = full + leftover
            total += full
        return total
