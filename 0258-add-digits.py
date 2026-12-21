# 258. Add Digits
# Problem: https://leetcode.com/problems/add-digits/
# Submitted: 2026-12-21 12:02 EST
# Intuition: Positive digital roots repeat every nine numbers.
# Approach: Handle zero separately, then return the remainder modulo nine or nine.
# Complexity: O(1) time and space for the bounded integer input.

class Solution:
    def addDigits(self, num: int) -> int:
        if num == 0:
            return 0
        return num % 9 or 9
