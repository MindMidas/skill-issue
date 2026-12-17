# 37. Sudoku Solver
# Problem: https://leetcode.com/problems/sudoku-solver/
# Submitted: 2026-12-17 16:12 EST
# Intuition: Try digits in empty cells while enforcing row, column, and box constraints.
# Approach: Track occupied digits in sets and backtrack over the initially empty cells in order.
# Complexity: O(9^E) worst-case time and O(E) recursion space for E empty cells on a fixed 9x9 board.

from collections import defaultdict


class Solution:
    def solveSudoku(self, board: list[list[str]]) -> None:
        rows = defaultdict(set)
        cols = defaultdict(set)
        squares = defaultdict(set)
        to_visit = []
        for r in range(len(board)):
            for c in range(len(board[r])):
                val = board[r][c]
                if val != ".":
                    rows[r].add(val)
                    cols[c].add(val)
                    squares[(r // 3) * 3 + (c // 3)].add(val)
                else:
                    to_visit.append((r, c))

        def dfs(i):
            if i == len(to_visit):
                return True
            r, c = to_visit[i]
            sq = (r // 3) * 3 + (c // 3)
            for n in range(1, 10):
                n = str(n)
                if n not in rows[r] and n not in cols[c] and n not in squares[sq]:
                    rows[r].add(n)
                    cols[c].add(n)
                    squares[sq].add(n)
                    board[r][c] = n
                    if dfs(i + 1):
                        return True
                    rows[r].remove(n)
                    cols[c].remove(n)
                    squares[sq].remove(n)
                    board[r][c] = "."
            return False

        dfs(0)
