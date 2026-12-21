# 77. Combinations
# Problem: https://leetcode.com/problems/combinations/
# Submitted: 2026-12-21 18:16 EST
# Intuition: Build increasing paths so each combination appears once.
# Approach: Backtrack from the next unused number and copy paths of length k.
# Complexity: O(sum(C(n, j), j=0..k) + k * C(n, k)) time and O(k) auxiliary space plus output.

class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        result = []

        def dfs(start, path):
            if len(path) == k:
                result.append(path.copy())
                return
            for num in range(start, n + 1):
                path.append(num)
                dfs(num + 1, path)
                path.pop()

        dfs(1, [])
        return result
