# 852. Peak Index in a Mountain Array
# Problem: https://leetcode.com/problems/peak-index-in-a-mountain-array/
# Submitted: 2026-12-10 10:44 EST
# Intuition: The adjacent slope tells which side of the peak contains the midpoint.
# Approach: Binary search right on an ascending slope and left otherwise.
# Complexity: O(log n) time and O(1) extra space.

class Solution:
    def peakIndexInMountainArray(self, arr: list[int]) -> int:
        left = 0
        right = len(arr) - 1
        while left < right:
            mid = (left + right) // 2
            if arr[mid] - arr[mid + 1] < 0:
                left = mid + 1
            else:
                right = mid
        return left
