# 2021. Brightest Position on Street
# Problem: https://leetcode.com/problems/brightest-position-on-street/
# Submitted: 2026-12-15 12:07 EST
# Intuition: Brightness changes only at light-range endpoints.
# Approach: Record inclusive-range difference events, sweep sorted positions, and keep the earliest maximum.
# Complexity: O(L log L) time and O(L) space for L lights.

from collections import defaultdict


class Solution:
    def brightestPosition(self, lights: list[list[int]]) -> int:
        brightness = defaultdict(int)
        best = float("-inf")
        idx = None
        for p, r in lights:
            brightness[p - r] += 1
            brightness[p + r + 1] -= 1
        curr = 0
        for pos in sorted(brightness):
            curr += brightness[pos]
            if curr > best:
                best = curr
                idx = pos
        return idx
