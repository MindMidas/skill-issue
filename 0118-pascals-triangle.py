# 118. Pascal's Triangle
# Problem: https://leetcode.com/problems/pascals-triangle/
# Submitted: 2026-12-07 16:59 EST
# Intuition: Each interior value is the sum of its two parents in the preceding row.
# Approach: Build rows from the previous row, placing ones at both ends.
# Complexity: O(r^2) time and output space for r rows.

class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        result = [[1]]
        for n in range(2, numRows + 1):
            level = [1]
            for i in range(n - 2):
                level.append(result[-1][i] + result[-1][i + 1])
            level.append(1)
            result.append(level)
        return result
