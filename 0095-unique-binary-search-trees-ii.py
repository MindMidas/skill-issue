# 95. Unique Binary Search Trees II
# Problem: https://leetcode.com/problems/unique-binary-search-trees-ii/
# Submitted: 2026-12-07 14:15 EST
# Intuition: Every root choice combines all valid left and right subtree shapes.
# Approach: Recursively generate trees for both value ranges and pair their roots.
# Complexity: O(n * C_n) upper-bound time and space for Catalan number C_n, including output.

from __future__ import annotations

# TreeNode is supplied by LeetCode.
class Solution:
    def generateTrees(self, n: int) -> list[TreeNode | None]:
        def dfs(low, high):
            if low > high:
                return [None]
            result = []
            for i in range(low, high + 1):
                left_trees = dfs(low, i - 1)
                right_trees = dfs(i + 1, high)
                for left in left_trees:
                    for right in right_trees:
                        root = TreeNode(i, left, right)
                        result.append(root)
            return result

        return dfs(1, n)
