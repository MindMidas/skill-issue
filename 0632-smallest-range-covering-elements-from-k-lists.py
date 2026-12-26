# 632. Smallest Range Covering Elements from K Lists
# Problem: https://leetcode.com/problems/smallest-range-covering-elements-from-k-lists/
# Submitted: 2026-12-26 12:22 EST
# Intuition: A sorted window covering every source list defines a valid range.
# Approach: Sort value/list pairs and shrink a frequency-counted window while all lists remain covered.
# Complexity: O(N log N) time and O(N + k) space for N total elements.

from collections import defaultdict


class Solution:
    def smallestRange(self, nums: list[list[int]]) -> list[int]:
        result = None
        best = float("inf")
        arr = []
        for i, row in enumerate(nums):
            for val in row:
                arr.append((val, i))
        arr.sort()
        freq = defaultdict(int)
        n = len(nums)
        left = 0
        for right in range(len(arr)):
            right_val, right_row = arr[right]
            freq[right_row] += 1
            while len(freq) == n:
                left_val, left_row = arr[left]
                width = right_val - left_val
                if width < best:
                    best = width
                    result = [left_val, right_val]
                freq[left_row] -= 1
                if freq[left_row] == 0:
                    del freq[left_row]
                left += 1
        return result
