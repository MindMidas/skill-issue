# 542. 01 Matrix
# Problem: https://leetcode.com/problems/01-matrix/
# Submitted: 2026-11-28 22:27 EST
# Intuition: Expanding from all zeroes simultaneously finds each nearest zero.
# Approach: Run multi-source BFS, updating the input matrix on the first visit.
# Complexity: O(rows * cols) time and space.

from collections import deque


class Solution:
    def updateMatrix(self, mat: list[list[int]]) -> list[list[int]]:
        rows = len(mat)
        cols = len(mat[0])

        def getNext(r, c):
            moves = ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1))
            valid = []
            for nr, nc in moves:
                if 0 <= nr < rows and 0 <= nc < cols:
                    valid.append((nr, nc))
            return valid

        visited = set()
        queue = deque([])
        for r in range(rows):
            for c in range(cols):
                if mat[r][c] == 0:
                    queue.append(((r, c), 0))
                    visited.add((r, c))
        while queue:
            (r, c), dist = queue.popleft()
            for nr, nc in getNext(r, c):
                if (nr, nc) not in visited:
                    mat[nr][nc] = dist + 1
                    visited.add((nr, nc))
                    queue.append(((nr, nc), dist + 1))
        return mat
