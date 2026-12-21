# 2256. Minimum Average Difference
# Problem: https://leetcode.com/problems/minimum-average-difference/
# Submitted: 2026-12-21 12:25 EST
# Intuition: Prefix sums give both rounded averages at every split.
# Approach: Compute prefix sums and update the best index only for a strictly smaller difference.
# Complexity: O(n) time and space.

class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        best = float("inf")
        best_idx = -1
        n = len(nums)
        prefix = [0] * n
        prefix[0] = nums[0]
        for i in range(1, n):
            prefix[i] = nums[i] + prefix[i - 1]
        for i in range(n):
            left_avg = prefix[i] // (i + 1)
            right_avg = (prefix[-1] - prefix[i]) // (n - i - 1) if i < n - 1 else 0
            avg_diff = abs(left_avg - right_avg)
            if best > avg_diff:
                best = avg_diff
                best_idx = i
        return best_idx
