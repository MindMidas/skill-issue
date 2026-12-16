# 50. Pow(x, n)
# Problem: https://leetcode.com/problems/powx-n/
# Submitted: 2026-12-16 13:46 EST
# Intuition: Repeated squaring builds the power from the binary digits of the exponent.
# Approach: Multiply on odd exponents, square the base, halve the exponent, and invert for negative n.
# Complexity: O(log(abs(n) + 1)) time and O(1) extra space.

class Solution:
    def myPow(self, x: float, n: int) -> float:
        result = 1
        exp = abs(n)
        while exp > 0:
            if exp % 2 == 1:
                result *= x
            x *= x
            exp //= 2
        return 1 / result if n < 0 else result
