# 64. Minimum Path Sum
# Problem: https://leetcode.com/problems/minimum-path-sum/
# Submitted: 2026-12-04 15:26 EST
# Intuition: A minimum path continues through the cheaper valid right or down neighbor.
# Approach: Memoize DFS from each grid cell to the bottom-right destination.
# Complexity: O(rows * cols) time and space.

class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        memo = {}

        def dfs(r, c):
            if r == rows - 1 and c == cols - 1:
                return grid[r][c]
            if (r, c) in memo:
                return memo[(r, c)]
            best = float("inf")
            if 0 <= c + 1 < cols:
                best = min(best, dfs(r, c + 1))
            if 0 <= r + 1 < rows:
                best = min(best, dfs(r + 1, c))
            best += grid[r][c]
            memo[(r, c)] = best
            return best

        return dfs(0, 0)
