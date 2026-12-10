# 1071. Greatest Common Divisor of Strings
# Problem: https://leetcode.com/problems/greatest-common-divisor-of-strings/
# Submitted: 2026-12-09 21:18 EST
# Intuition: A repeating divisor must have a length that divides both strings.
# Approach: Try candidate prefixes from longest to shortest and verify their repetitions.
# Complexity: O(min(m, n) * (m + n)) upper-bound time and O(m + n) space.

class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        small = str2 if len(str2) <= len(str1) else str1
        for size in range(len(small), 0, -1):
            if len(str2) % size == 0 and len(str1) % size == 0:
                candidate = small[:size]
                times1 = len(str1) // size
                times2 = len(str2) // size
                if candidate * times1 == str1 and candidate * times2 == str2:
                    return candidate
        return ""
