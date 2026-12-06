# 94. Binary Tree Inorder Traversal
# Problem: https://leetcode.com/problems/binary-tree-inorder-traversal/
# Submitted: 2026-12-06 18:21 EST
# Intuition: An explicit stack remembers ancestors while descending left.
# Approach: Push the left path, visit the next stacked node, then traverse its right subtree.
# Complexity: O(n) time and O(h) auxiliary space excluding output.

from __future__ import annotations

# TreeNode is supplied by LeetCode.
class Solution:
    def inorderTraversal(self, root: TreeNode | None) -> list[int]:
        if root is None:
            return []
        stack = []
        result = []
        node = root
        while node or stack:
            if node is not None:
                stack.append(node)
                node = node.left
            else:
                node = stack.pop()
                result.append(node.val)
                node = node.right
        return result
