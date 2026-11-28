# 1283. Find the Smallest Divisor Given a Threshold
# Problem: https://leetcode.com/problems/find-the-smallest-divisor-given-a-threshold/
# Submitted: 2026-11-28 15:10 EST
# Intuition: The rounded-up quotient sum decreases as the divisor grows.
# Approach: Binary search the first divisor whose quotient sum meets the threshold.
# Complexity: O(n log max(nums)) time and O(1) extra space.

import math


class Solution:
    def smallestDivisor(self, nums: list[int], threshold: int) -> int:
        def isValidDivisor(divisor):
            total = 0
            for n in nums:
                total += math.ceil(n / divisor)
            return total <= threshold

        left = 1
        right = max(nums)
        while left < right:
            mid = left + (right - left) // 2
            if isValidDivisor(mid):
                right = mid
            else:
                left = mid + 1
        return left
