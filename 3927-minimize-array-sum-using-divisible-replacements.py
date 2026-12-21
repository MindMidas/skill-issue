# 3927. Minimize Array Sum Using Divisible Replacements
# Problem: https://leetcode.com/problems/minimize-array-sum-using-divisible-replacements/
# Submitted: 2026-12-21 11:54 EST
# Intuition: Process smaller divisors first so their remaining multiples take the cheapest available value.
# Approach: Count values, sort unique divisors, and consume their multiples once from the frequency map.
# Complexity: O(n + u log u + M log M) upper-bound time and O(u) space.

from collections import defaultdict


class Solution:
    def minArraySum(self, nums: list[int]) -> int:
        total = 0
        freq = defaultdict(int)
        for num in nums:
            freq[num] += 1
        unique = sorted(freq)
        largest = max(nums)
        for a in unique:
            if a not in freq:
                continue
            for b in range(a, largest + 1, a):
                if b in freq:
                    total += a * freq[b]
                    del freq[b]
        return total
