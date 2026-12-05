# 72. Edit Distance
# Problem: https://leetcode.com/problems/edit-distance/
# Submitted: 2026-12-05 17:26 EST
# Intuition: Matching characters need no edit; otherwise choose insert, delete, or replace.
# Approach: Memoize the minimum edit count for every pair of suffix positions.
# Complexity: O(m * n + m + n) time and space including the recursion stack.

class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        i = j = 0
        memo = {}

        def dfs(i, j):
            if i == len(word1):
                return len(word2) - j
            if j == len(word2):
                return len(word1) - i
            if (i, j) in memo:
                return memo[(i, j)]
            if word1[i] == word2[j]:
                memo[(i, j)] = dfs(i + 1, j + 1)
                return memo[(i, j)]
            memo[(i, j)] = 1 + min(
                dfs(i, j + 1),  # insert
                dfs(i + 1, j),  # delete
                dfs(i + 1, j + 1),  # replace
            )
            return memo[(i, j)]

        return dfs(0, 0)
