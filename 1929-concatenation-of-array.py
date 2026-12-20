# 1929. Concatenation of Array
# Problem: https://leetcode.com/problems/concatenation-of-array/
# Submitted: 2026-12-20 12:03 EST
# Intuition: Fill both copies of each value in a single pass.
# Approach: Allocate 2 * n slots and write nums[i] at i and i + n.
# Complexity: O(n) time and O(n) output space; O(1) auxiliary space.

class Solution:
    def getConcatenation(self, nums: list[int]) -> list[int]:
        # Goal: return nums concatenated with itself.
        # Rules: preserve the order and place each num at i and i + n.
        # Intuition: allocate twice the space and fill both copies in one pass.

        n = len(nums)
        result = [0] * (2 * n)

        for i, num in enumerate(nums):
            # place num in both halves
            result[i] = num
            result[i + n] = num

        return result
