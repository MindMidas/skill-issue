# 2022. Convert 1D Array Into 2D Array
# Problem: https://leetcode.com/problems/convert-1d-array-into-2d-array/
# Submitted: 2026-12-09 17:09 EST
# Intuition: Each flat index maps to one row and column in row-major order.
# Approach: Check the required size, allocate the matrix, and place values using quotient and remainder.
# Complexity: O(m * n) time and output space for valid dimensions; O(1) auxiliary space.

class Solution:
    def construct2DArray(self, original: list[int], m: int, n: int) -> list[list[int]]:
        if len(original) != m * n:
            return []
        result = [[0] * n for _ in range(m)]
        for i, num in enumerate(original):
            r = i // n
            c = i % n
            result[r][c] = num
        return result
