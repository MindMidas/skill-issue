# 120. Triangle
# Problem: https://leetcode.com/problems/triangle/
# Submitted: 2026-12-07 17:36 EST
# Intuition: The best path from a cell continues through its cheaper child.
# Approach: Memoize DFS over the two adjacent positions in the next row.
# Complexity: O(r^2) time and space for r rows.

class Solution:
    def minimumTotal(self, triangle: list[list[int]]) -> int:
        memo = {}
        rows = len(triangle)

        def dfs(r, c):
            if r == rows - 1:
                return triangle[r][c]
            if (r, c) in memo:
                return memo[(r, c)]
            best = triangle[r][c] + min(dfs(r + 1, c), dfs(r + 1, c + 1))
            memo[(r, c)] = best
            return best

        return dfs(0, 0)
