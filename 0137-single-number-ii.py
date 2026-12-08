# 137. Single Number II
# Problem: https://leetcode.com/problems/single-number-ii/
# Submitted: 2026-12-08 10:13 EST
# Intuition: Bits contributed by numbers appearing three times vanish modulo three.
# Approach: Count each of 32 bits, reconstruct the result, and convert its sign bit.
# Complexity: O(32 * n) time and O(1) extra space.

class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        result = 0
        for i in range(32):
            count = 0
            for num in nums:
                count += (num >> i) & 1
            if count % 3 == 1:
                result |= (1 << i)
        if result >= (1 << 31):
            result -= (1 << 32)
        return result
