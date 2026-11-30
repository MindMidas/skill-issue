# 112. Path Sum
# Problem: https://leetcode.com/problems/path-sum/
# Submitted: 2026-11-30 13:03 EST
# Intuition: Accumulate each root-to-leaf path and check the sum at its leaf.
# Approach: Depth-first search both children while carrying the running total.
# Complexity: O(n) time and O(h) recursion space.

from __future__ import annotations

# TreeNode is supplied by LeetCode.
class Solution:
    def hasPathSum(self, root: TreeNode | None, targetSum: int) -> bool:
        def dfs(node, total):
            if not node:
                return False
            total += node.val
            if node and not node.left and not node.right:
                if total == targetSum:
                    return True
                else:
                    return False
            if dfs(node.left, total) or dfs(node.right, total):
                return True
            return False

        return dfs(root, 0)
