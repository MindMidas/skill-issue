# 7. Reverse Integer
# Problem: https://leetcode.com/problems/reverse-integer/
# Submitted: 2026-12-04 10:38 EST
# Intuition: Reverse the digits and compare against the signed 32-bit limit.
# Approach: Strip the reversed sign and leading zeroes, check bounds, then restore the sign.
# Complexity: O(d) time and space for d digits.

class Solution:
    def reverse(self, x: int) -> int:
        negative = x < 0
        MIN = "2147483648"
        MAX = "2147483647"
        x = str(x)[::-1]
        n = len(x)
        if negative:
            limit = MIN
        else:
            limit = MAX
        if negative:
            x = x[:n - 1]
        x = x.lstrip("0") or "0"
        if len(x) < len(limit) or (len(x) == len(limit) and x <= limit):
            return int(("-" if negative else "") + x)
        return 0
