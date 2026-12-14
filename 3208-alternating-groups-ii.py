# 3208. Alternating Groups II
# Problem: https://leetcode.com/problems/alternating-groups-ii/
# Submitted: 2026-12-14 12:33 EST
# Intuition: A window alternates when the current alternating streak is at least k long.
# Approach: Scan n + k - 1 circular positions with modulo indexing and count qualifying endpoints.
# Complexity: O(n + k) time and O(1) extra space.

from typing import List


class Solution:
    def numberOfAlternatingGroups(self, colors: List[int], k: int) -> int:
        total = 0
        n = len(colors)
        streak = 1
        for right in range(1, n + k - 1):
            if colors[right % n] != colors[(right - 1) % n]:
                streak += 1
            else:
                streak = 1
            if streak >= k:
                total += 1
        return total
