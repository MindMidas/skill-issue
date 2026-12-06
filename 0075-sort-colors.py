# 75. Sort Colors
# Problem: https://leetcode.com/problems/sort-colors/
# Submitted: 2026-12-05 19:23 EST
# Intuition: Track where the one and two regions begin while scanning new values.
# Approach: Insert zeroes and ones into their regions through swaps and update region boundaries.
# Complexity: O(n) time and O(1) extra space.

class Solution:
    def sortColors(self, nums: list[int]) -> None:
        first = {1: None, 2: None}
        for i, num in enumerate(nums):
            if num == 0:
                if first[1] is not None:
                    nums[first[1]], nums[i] = 0, 1
                    first[1] += 1
                    if first[2] is not None:
                        nums[first[2]], nums[i] = 1, 2
                        first[2] += 1
                elif first[2] is not None:
                    nums[first[2]], nums[i] = 0, 2
                    first[2] += 1
            elif num == 1:
                if first[1] is None:
                    first[1] = first[2] if first[2] is not None else i
                if first[2] is not None:
                    nums[first[2]], nums[i] = 1, 2
                    first[2] += 1
            else:
                if first[2] is None:
                    first[2] = i
