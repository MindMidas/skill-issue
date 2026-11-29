# 268. Missing Number
# Problem: https://leetcode.com/problems/missing-number/
# Submitted: 2026-11-28 22:51 EST
# Intuition: The missing number is the difference between the expected and actual sums.
# Approach: Subtract the array sum from n * (n + 1) // 2.
# Complexity: O(n) time and O(1) extra space.

class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        n = len(nums)
        expected = n * (n + 1) // 2
        total = sum(nums)
        return expected - total
