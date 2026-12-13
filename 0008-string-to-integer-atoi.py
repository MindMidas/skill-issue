# 8. String to Integer (atoi)
# Problem: https://leetcode.com/problems/string-to-integer-atoi/
# Submitted: 2026-12-13 15:05 EST
# Intuition: Parse only the initial signed integer and clamp before exceeding 32-bit bounds.
# Approach: Skip spaces, read one optional sign, and accumulate digits until a nondigit or overflow.
# Complexity: O(n) time and O(1) extra space.

class Solution:
    def myAtoi(self, s: str) -> int:
        i = 0
        sign = 1
        result = 0
        n = len(s)
        MIN = -(2 ** 31)
        MAX = 2 ** 31 - 1
        while i < n and s[i] == " ":
            i += 1
        if i < n and s[i] in ("+", "-"):
            if s[i] == "-":
                sign = -1
            i += 1
        while i < n and s[i].isdigit():
            digit = ord(s[i]) - ord("0")
            result = result * 10 + digit
            if sign * result < MIN:
                return MIN
            if sign * result > MAX:
                return MAX
            i += 1
        return sign * result
