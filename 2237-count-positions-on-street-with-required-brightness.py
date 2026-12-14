# 2237. Count Positions on Street With Required Brightness
# Problem: https://leetcode.com/problems/count-positions-on-street-with-required-brightness/
# Submitted: 2026-12-14 16:00 EST
# Intuition: A difference array accumulates the number of lights covering each position.
# Approach: Clip each light range, record its endpoints, and compare prefix brightness against requirements.
# Complexity: O(n + L) time and O(n) space.

class Solution:
    def meetRequirement(self, n: int, lights: list[list[int]], requirement: list[int]) -> int:
        freq = [0] * (n + 1)
        total = 0
        for p, r in lights:
            left = max(0, p - r)
            right = min(n - 1, p + r)
            freq[left] += 1
            freq[right + 1] -= 1
        brightness = 0
        for i in range(n):
            brightness += freq[i]
            if brightness >= requirement[i]:
                total += 1
        return total
