# 119. Pascal's Triangle II
# Problem: https://leetcode.com/problems/pascals-triangle-ii/
# Submitted: 2026-12-07 17:22 EST
# Intuition: Successive binomial coefficients follow a multiplicative recurrence.
# Approach: Build the requested row using the previous coefficient and an exact integer division.
# Complexity: O(r) arithmetic operations and O(r) output space.

class Solution:
    def getRow(self, rowIndex: int) -> list[int]:
        row = [1]
        for i in range(1, rowIndex + 1):
            row.append(row[-1] * (rowIndex - i + 1) // i)
        return row
