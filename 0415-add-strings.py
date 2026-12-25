# 415. Add Strings
# Problem: https://leetcode.com/problems/add-strings/
# Submitted: 2026-12-25 12:40 EST
# Intuition: Add aligned digits backwards with a carry, as in column addition.
# Approach: Pad the shorter string, collect result digits in reverse, then reverse and join.
# Complexity: O(max(m, n)) time and space.

class Solution:
    def addStrings(self, num1: str, num2: str) -> str:
        n1 = len(num1)
        n2 = len(num2)
        if n1 > n2:
            num2 = ('0' * (n1 - n2)) + num2
        elif n2 > n1:
            num1 = ('0' * (n2 - n1)) + num1
        result = []
        carry = 0
        for i in range(max(n1, n2) - 1, -1, -1):
            total = int(num1[i]) + int(num2[i]) + carry
            carry = total // 10
            result.append(str(total % 10))
        if carry != 0:
            result.append(str(carry))
        result.reverse()
        return "".join(result)
