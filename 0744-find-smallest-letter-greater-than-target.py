# 744. Find Smallest Letter Greater Than Target
# Problem: https://leetcode.com/problems/find-smallest-letter-greater-than-target/
# Submitted: 2026-12-09 13:37 EST
# Intuition: The answer is the first strictly greater sorted letter, wrapping if none exists.
# Approach: Binary search an upper bound and wrap the final index with modulo.
# Complexity: O(log n) time and O(1) extra space.

class Solution:
    def nextGreatestLetter(self, letters: list[str], target: str) -> str:
        n = len(letters)
        left = 0
        right = n
        while left < right:
            mid = (right + left) // 2
            if letters[mid] > target:
                right = mid
            else:
                left = mid + 1
        return letters[left % n]
