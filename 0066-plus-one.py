# 66. Plus One
# Problem: https://leetcode.com/problems/plus-one/
# Submitted: 2026-12-05 15:16 EST
# Intuition: Only a trailing run of nines propagates the added one.
# Approach: Increment backwards, reset overflowing digits, and prepend one if all digits overflow.
# Complexity: O(n) time and O(1) auxiliary space, with O(n) allocation on overflow.

class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        carry = 1
        n = len(digits)
        for i in range(n - 1, -1, -1):
            digits[i] += 1
            if digits[i] > 9:
                digits[i] = 0
            else:
                carry = 0
                break
        return [1] + digits if carry else digits
