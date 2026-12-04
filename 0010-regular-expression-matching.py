# 10. Regular Expression Matching
# Problem: https://leetcode.com/problems/regular-expression-matching/
# Submitted: 2026-12-04 11:17 EST
# Intuition: A starred element can be skipped or consume a matching character.
# Approach: Memoize DFS over string and pattern indices, requiring a full match.
# Complexity: O((m + 1) * (n + 1)) time and space.

class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        memo = {}

        def dfs(i, j):
            if j == len(p):
                return i == len(s)
            if (i, j) in memo:
                return memo[(i, j)]
            match = i < len(s) and (s[i] == p[j] or p[j] == ".")
            if j + 1 < len(p) and p[j + 1] == '*':
                memo[(i, j)] = dfs(i, j + 2) or (match and dfs(i + 1, j))
            else:
                memo[(i, j)] = match and dfs(i + 1, j + 1)
            return memo[(i, j)]

        return dfs(0, 0)
