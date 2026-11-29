# 451. Sort Characters By Frequency
# Problem: https://leetcode.com/problems/sort-characters-by-frequency/
# Submitted: 2026-11-28 22:37 EST
# Intuition: Group equal characters and emit larger groups first.
# Approach: Count characters, sort by descending count, and join repeated groups.
# Complexity: O(n + u log u) time and O(n + u) space for u distinct characters.

from collections import defaultdict


class Solution:
    def frequencySort(self, s: str) -> str:
        result = []
        freq = defaultdict(int)
        for c in s:
            freq[c] += 1
        for char, value in sorted(freq.items(), key=lambda item: -item[1]):
            result.append(char * value)
        return "".join(result)
