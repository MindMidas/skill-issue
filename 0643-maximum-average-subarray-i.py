# 643. Maximum Average Subarray I
# Problem: https://leetcode.com/problems/maximum-average-subarray-i/
# Submitted: 2026-12-09 13:11 EST
# Intuition: Only fixed-length windows need comparison.
# Approach: Update a running average while adding the right value and removing excess left values.
# Complexity: O(n) time and O(1) extra space.

class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        left = 0
        best = float("-inf")
        avg = 0
        for right, num in enumerate(nums):
            size = right - left + 1
            avg = ((avg * (size - 1)) + num) / size
            if size < k:
                continue
            if size > k:
                avg = (avg * size - nums[left]) / (size - 1)
                left += 1
                size -= 1
            if size == k:
                best = max(best, avg)
        return best
