# 190. Reverse Bits
# Problem: https://leetcode.com/problems/reverse-bits/
# Submitted: 2026-12-12 15:09 EST
# Intuition: Consume low bits while building the answer from left to right.
# Approach: Shift exactly 32 bits from the input into a reversed result.
# Complexity: O(32) time and O(1) extra space.

class Solution:
    def reverseBits(self, n: int) -> int:
        result = 0
        for _ in range(32):
            bit = n & 1
            result = (result << 1) | bit
            n >>= 1
        return result
