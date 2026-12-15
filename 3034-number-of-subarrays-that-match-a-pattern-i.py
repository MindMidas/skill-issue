# 3034. Number of Subarrays That Match a Pattern I
# Problem: https://leetcode.com/problems/number-of-subarrays-that-match-a-pattern-i/
# Submitted: 2026-12-15 10:17 EST
# Intuition: Replace adjacent values by their increase, decrease, or equality relation.
# Approach: Build the relation array and compare every pattern-length slice.
# Complexity: O(n * m) time and O(n + m) space.

from typing import List


class Solution:
    def countMatchingSubarrays(self, nums: List[int], pattern: List[int]) -> int:
        total = 0
        relation = []
        n = len(nums)
        m = len(pattern)
        for i in range(n - 1):
            j = i + 1
            if nums[i] == nums[j]:
                relation.append(0)
            elif nums[i] > nums[j]:
                relation.append(-1)
            else:
                relation.append(1)
        for i in range(len(relation) - m + 1):
            if relation[i:i + m] == pattern:
                total += 1
        return total
