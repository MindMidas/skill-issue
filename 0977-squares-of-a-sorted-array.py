# 977. Squares of a Sorted Array
# Problem: https://leetcode.com/problems/squares-of-a-sorted-array/
# Submitted: 2026-12-09 12:28 EST
# Intuition: The largest remaining square comes from one of the two array ends.
# Approach: Append the larger endpoint square, move that pointer, and reverse the result.
# Complexity: O(n) time and output space; O(1) auxiliary space.

class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        result = []
        left = 0
        right = len(nums) - 1
        while left <= right:
            ls = nums[left] ** 2
            rs = nums[right] ** 2
            if ls > rs:
                result.append(ls)
                left += 1
            else:
                result.append(rs)
                right -= 1
        result.reverse()
        return result
