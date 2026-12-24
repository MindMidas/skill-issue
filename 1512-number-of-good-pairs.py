# 1512. Number of Good Pairs
# Problem: https://leetcode.com/problems/number-of-good-pairs/
# Submitted: 2026-12-24 12:44 EST
# Intuition: Each value forms a pair with every prior occurrence of that value.
# Approach: Add the current frequency to the answer before incrementing it.
# Complexity: O(n) expected time and O(u) space for u distinct values.

from collections import defaultdict


class Solution:
    def numIdenticalPairs(self, nums: list[int]) -> int:
        gp = 0
        freq = defaultdict(int)
        for num in nums:
            gp += freq[num]
            freq[num] += 1
        return gp
