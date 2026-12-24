# 860. Lemonade Change
# Problem: https://leetcode.com/problems/lemonade-change/
# Submitted: 2026-12-24 12:36 EST
# Intuition: Preserve five-dollar bills by giving ten plus five for fifteen-dollar change when possible.
# Approach: Track bill counts, dispense change greedily, and collect each customer bill.
# Complexity: O(n) time and O(1) space.

from collections import defaultdict


class Solution:
    def lemonadeChange(self, bills: list[int]) -> bool:
        freq = defaultdict(int)
        for b in bills:
            change = b - 5
            if change == 15:
                if freq[10] > 0 and freq[5] > 0:
                    freq[10] -= 1
                    freq[5] -= 1
                elif freq[5] >= 3:
                    freq[5] -= 3
                else:
                    return False
            elif change == 5:
                if freq[5] > 0:
                    freq[5] -= 1
                else:
                    return False
            freq[b] += 1
        return True
