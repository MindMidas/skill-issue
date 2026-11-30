# 240. Search a 2D Matrix II
# Problem: https://leetcode.com/problems/search-a-2d-matrix-ii/
# Submitted: 2026-11-30 13:59 EST
# Intuition: Only rows whose endpoints bracket the target need searching.
# Approach: Check each row range, then binary search eligible rows.
# Complexity: O(rows * log(cols + 1)) time and O(1) extra space.

from typing import List


class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows = len(matrix)
        cols = len(matrix[0])
        for row in range(rows):
            left = 0
            right = cols - 1
            if matrix[row][left] <= target <= matrix[row][right]:
                while left <= right:
                    mid = (left + right) // 2
                    mid_val = matrix[row][mid]
                    if mid_val == target:
                        return True
                    elif mid_val < target:
                        left = mid + 1
                    else:
                        right = mid - 1
        return False
