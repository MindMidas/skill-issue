# 583. Delete Operation for Two Strings
# Problem: https://leetcode.com/problems/delete-operation-for-two-strings/
# Submitted: 2026-11-30 14:16 EST
# Intuition: Keep the longest common subsequence and delete everything else.
# Approach: Memoize DFS over both string positions, matching or skipping characters.
# Complexity: O(m * n) time and O(m * n + m + n) space.

class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        memo = {}

        def dfs(i, j):
            if i >= len(word1) or j >= len(word2):
                return 0
            if (i, j) in memo:
                return memo[(i, j)]
            if word1[i] == word2[j]:
                result = 1 + dfs(i + 1, j + 1)
            else:
                result = max(dfs(i + 1, j), dfs(i, j + 1))
            memo[(i, j)] = result
            return result

        lcs = dfs(0, 0)
        return len(word1) + len(word2) - 2 * lcs
