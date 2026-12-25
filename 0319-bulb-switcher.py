# 319. Bulb Switcher
# Problem: https://leetcode.com/problems/bulb-switcher/
# Submitted: 2026-12-25 13:00 EST
# Intuition: Only perfect squares have an odd number of divisors and stay on.
# Approach: Count perfect squares up to n using the integer square root.
# Complexity: O(1) time and space for bounded integer inputs.

from math import isqrt


class Solution:
    def bulbSwitch(self, n: int) -> int:
        return isqrt(n)
