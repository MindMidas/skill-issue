# 67. Add Binary
# Problem: https://leetcode.com/problems/add-binary/
# Submitted: 2026-12-05 16:25 EST
# Intuition: Add aligned binary digits from right to left with a carry.
# Approach: Pad both inputs, store each result bit, and prepend any final carry.
# Complexity: O(max(m, n)) time and space.

class Solution:
    def addBinary(self, a: str, b: str) -> str:
        if a == '0' or b == '0':
            return b if a == '0' else a
        n = max(len(a), len(b))
        a = ('0' * (n - len(a))) + a
        b = ('0' * (n - len(b))) + b
        carry = 0
        result = [0] * n
        for i in range(n - 1, -1, -1):
            total = int(a[i]) + int(b[i]) + carry
            result[i] = str(total % 2)
            carry = total // 2
        return str(carry) + "".join(result) if carry else "".join(result)
