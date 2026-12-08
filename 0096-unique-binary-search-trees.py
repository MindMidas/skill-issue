# 96. Unique Binary Search Trees
# Problem: https://leetcode.com/problems/unique-binary-search-trees/
# Submitted: 2026-12-08 10:51 EST
# Intuition: Each root combines every possible left subtree with every possible right subtree.
# Approach: Memoize the count for each subtree size and sum products over root choices.
# Complexity: O(n^2) time and O(n) space.

class Solution:
    def numTrees(self, n: int) -> int:
        memo = {}

        def dfs(n):
            if n <= 1:
                return 1
            if n in memo:
                return memo[n]
            total = 0
            for i in range(1, n + 1):
                left = dfs(i - 1)
                right = dfs(n - i)
                total += left * right
            memo[n] = total
            return total

        return dfs(n)
