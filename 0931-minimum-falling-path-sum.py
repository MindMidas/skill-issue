# 931. Minimum Falling Path Sum
# Problem: https://leetcode.com/problems/minimum-falling-path-sum/
# Submitted: 2026-11-28 17:55 EST
# Intuition: The best path from a cell continues through its cheapest valid child.
# Approach: Memoize the minimum suffix path for each cell and try every top-row start.
# Complexity: O(n^2) time and space for an n by n matrix.

class Solution:
    def minFallingPathSum(self, matrix: list[list[int]]) -> int:
        rows = len(matrix) - 1
        cols = len(matrix[0]) - 1

        def nextMoves(r, c):
            moves = [(r + 1, c), (r + 1, c + 1), (r + 1, c - 1)]
            valid = []
            for nr, nc in moves:
                if 0 <= nr <= rows and 0 <= nc <= cols:
                    valid.append((nr, nc))
            return valid

        memo = {}

        def dfs(r, c):
            if r == rows:
                return matrix[r][c]
            if (r, c) in memo:
                return memo[(r, c)]
            best = float("inf")
            for nr, nc in nextMoves(r, c):
                best = min(best, dfs(nr, nc))
            memo[(r, c)] = best + matrix[r][c]
            return memo[(r, c)]

        best = float("inf")
        for c in range(cols + 1):
            best = min(best, dfs(0, c))
        return best
