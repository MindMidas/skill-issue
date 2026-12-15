# 539. Minimum Time Difference
# Problem: https://leetcode.com/problems/minimum-time-difference/
# Submitted: 2026-12-15 10:44 EST
# Intuition: The closest pair is adjacent in sorted circular time order.
# Approach: Sort the times, convert neighboring pairs to minutes, and include the midnight wraparound.
# Complexity: O(n log n) time and O(n) sorting space.

class Solution:
    def findMinDifference(self, timePoints: list[str]) -> int:
        timePoints.sort()
        best = float("inf")
        n = len(timePoints)
        for i in range(n):
            j = (i + 1) % n
            t1 = int(timePoints[i][:2]) * 60 + int(timePoints[i][3:])
            t2 = int(timePoints[j][:2]) * 60 + int(timePoints[j][3:])
            best = min(best, (t2 - t1) % 1440)
        return best
