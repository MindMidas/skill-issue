# 617. Merge Two Binary Trees
# Problem: https://leetcode.com/problems/merge-two-binary-trees/
# Submitted: 2026-12-09 16:38 EST
# Intuition: Overlapping nodes add their values; a missing branch reuses the other tree.
# Approach: Recursively merge children into the first tree and return its updated root.
# Complexity: O(min(n1, n2)) time and O(min(h1, h2)) recursion space for nonempty trees.

from __future__ import annotations

# TreeNode is supplied by LeetCode.
class Solution:
    def mergeTrees(self, root1: TreeNode | None, root2: TreeNode | None) -> TreeNode | None:
        def dfs(node1, node2):
            if not node1:
                return node2
            if not node2:
                return node1
            node1.left = dfs(node1.left, node2.left)
            node1.right = dfs(node1.right, node2.right)
            node1.val += node2.val
            return node1

        return dfs(root1, root2)
