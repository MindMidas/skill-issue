# 63. Unique Paths II
# Problem: https://leetcode.com/problems/unique-paths-ii/
# Submitted: 2026-12-04 15:04 EST
# Intuition: Count valid continuations from each cell while avoiding obstacles.
# Approach: Memoize DFS over right and down moves, rejecting a blocked starting cell.
# Complexity: O(rows * cols) time and space.

class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: list[list[int]]) -> int:
        rows = len(obstacleGrid)
        cols = len(obstacleGrid[0])
        total = 0

        def nextMoves(r, c):
            moves = [(r, c + 1), (r + 1, c)]
            valid = []
            for nr, nc in moves:
                if 0 <= nr < rows and 0 <= nc < cols and obstacleGrid[nr][nc] == 0:
                    valid.append((nr, nc))
            return valid

        if obstacleGrid[0][0] == 1:
            return 0
        memo = {}

        def dfs(r, c):
            if r == rows - 1 and c == cols - 1:
                return 1
            if (r, c) in memo:
                return memo[(r, c)]
            ways = 0
            for nr, nc in nextMoves(r, c):
                ways += dfs(nr, nc)
            memo[(r, c)] = ways
            return ways

        return dfs(0, 0)
