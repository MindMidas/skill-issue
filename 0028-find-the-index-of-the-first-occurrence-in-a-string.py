# 28. Find the Index of the First Occurrence in a String
# Problem: https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/
# Submitted: 2026-12-03 12:22 EST
# Intuition: Compare each candidate substring with the needle.
# Approach: Slide a needle-sized slice from left to right and return the first match.
# Complexity: O(n * m) time and O(m) temporary slicing space.

class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        n = len(haystack)
        m = len(needle)
        left = 0
        for right in range(m, n + 1):
            if haystack[left:right] == needle:
                return left
            left += 1
        return -1
