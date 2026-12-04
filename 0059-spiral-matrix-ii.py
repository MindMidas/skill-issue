# 59. Spiral Matrix II
# Problem: https://leetcode.com/problems/spiral-matrix-ii/
# Submitted: 2026-12-04 12:28 EST
# Intuition: Keep moving forward and turn clockwise at boundaries or filled cells.
# Approach: Fill successive values while tracking the current position and direction.
# Complexity: O(n^2) time and output space; O(1) auxiliary space.

class Solution:
    def generateMatrix(self, n: int) -> list[list[int]]:
        matrix = [[0] * n for _ in range(n)]

        def nextValidSquare(r, c, d):
            moves = [(r, c + 1), (r + 1, c), (r, c - 1), (r - 1, c)]
            nr, nc = moves[d]
            if not (0 <= nr < n and 0 <= nc < n) or matrix[nr][nc] != 0:
                d = (d + 1) % 4
                nr, nc = moves[d]
            return ((nr, nc), d)

        r = c = d = 0
        for i in range(1, (n ** 2) + 1):
            matrix[r][c] = i
            (r, c), d = nextValidSquare(r, c, d)
        return matrix
