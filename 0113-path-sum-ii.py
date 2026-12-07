# 113. Path Sum II
# Problem: https://leetcode.com/problems/path-sum-ii/
# Submitted: 2026-12-07 14:59 EST
# Intuition: Keep the current root-to-node path and record it only at matching leaves.
# Approach: Backtrack with a shared path list and running total, copying successful paths.
# Complexity: O(n + K) time and O(h + K) space, where K is the total output length.

from __future__ import annotations

# TreeNode is supplied by LeetCode.
class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> list[list[int]]:
        if not root:
            return []
        result = []

        def dfs(node, path, total):
            path.append(node.val)
            total += node.val
            if total == targetSum and not node.left and not node.right:
                result.append(path.copy())
            if node.left:
                dfs(node.left, path, total)
            if node.right:
                dfs(node.right, path, total)
            path.pop()

        dfs(root, [], 0)
        return result
