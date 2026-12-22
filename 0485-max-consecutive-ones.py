# 485. Max Consecutive Ones
# Problem: https://leetcode.com/problems/max-consecutive-ones/
# Submitted: 2026-12-22 14:13 EST
# Intuition: Track a contiguous streak, resetting it whenever a zero appears.
# Approach: Save the best streak at each zero and check the trailing streak after the scan.
# Complexity: O(n) time and O(1) space.

class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        # Goal: return the maximum number of consecutive ones.
        # Rules: nums contains only 0s and 1s. Count only contiguous ones.
        # Intuition: track the current streak, save the best and reset on zero.
        # Check the final streak after the loop in case nums ends with ones.

        best = 0
        curr = 0
        for num in nums:
            if num == 1:
                curr += 1
            else:
                best = max(best, curr)
                curr = 0
        best = max(best, curr)
        return best
