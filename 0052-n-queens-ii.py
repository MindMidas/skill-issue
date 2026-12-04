# 52. N-Queens II
# Problem: https://leetcode.com/problems/n-queens-ii/
# Submitted: 2026-12-04 11:34 EST
# Intuition: Place one queen per row and reject occupied columns and diagonals.
# Approach: Backtrack with sets for columns, row + column, and row - column.
# Complexity: O(n * n!) upper-bound time and O(n) auxiliary space.

class Solution:
    def totalNQueens(self, n: int) -> int:
        cols = set()
        p_diag = set()
        n_diag = set()

        def dfs(row):
            if row == n:
                return 1
            count = 0
            for col in range(n):
                if col not in cols and row + col not in p_diag and row - col not in n_diag:
                    cols.add(col)
                    p_diag.add(row + col)
                    n_diag.add(row - col)
                    count += dfs(row + 1)
                    cols.remove(col)
                    p_diag.remove(row + col)
                    n_diag.remove(row - col)
            return count

        return dfs(0)
