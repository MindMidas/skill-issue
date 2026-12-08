# 149. Max Points on a Line
# Problem: https://leetcode.com/problems/max-points-on-a-line/
# Submitted: 2026-12-08 12:51 EST
# Intuition: Points sharing a slope from one anchor lie on the same line.
# Approach: Count floating-point slopes to later points for each anchor; handle vertical lines separately.
# Complexity: O(n^2) time and O(n) extra space.

from collections import defaultdict


class Solution:
    def maxPoints(self, points: list[list[int]]) -> int:
        best = 0
        for i, (x1, y1) in enumerate(points):
            freq = defaultdict(int)
            for j in range(i + 1, len(points)):
                (x2, y2) = points[j]
                dx = x2 - x1
                dy = y2 - y1
                if dx == 0:
                    slope = float("inf")
                else:
                    slope = dy / dx
                freq[slope] += 1
            best = max(best, max(freq.values(), default=0) + 1)
        return best
