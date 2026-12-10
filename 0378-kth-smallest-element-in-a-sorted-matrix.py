# 378. Kth Smallest Element in a Sorted Matrix
# Problem: https://leetcode.com/problems/kth-smallest-element-in-a-sorted-matrix/
# Submitted: 2026-12-10 14:43 EST
# Intuition: Count how many matrix entries are at most a candidate value.
# Approach: Binary search the value range using a bottom-left staircase count.
# Complexity: O(n log(R + 1)) time and O(1) extra space, where R is the value range.

class Solution:
    def kthSmallest(self, matrix: list[list[int]], k: int) -> int:
        n = len(matrix)
        left = matrix[0][0]
        right = matrix[-1][-1]
        while left < right:
            mid = (left + right) // 2
            row = n - 1
            col = 0
            count = 0
            while row >= 0 and col < n:
                if matrix[row][col] <= mid:
                    count += row + 1
                    col += 1
                else:
                    row -= 1
            if count < k:
                left = mid + 1
            else:
                right = mid
        return left
