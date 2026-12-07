# 107. Binary Tree Level Order Traversal II
# Problem: https://leetcode.com/problems/binary-tree-level-order-traversal-ii/
# Submitted: 2026-12-07 14:28 EST
# Intuition: Reversing top-down BFS levels gives the requested bottom-up order.
# Approach: Collect values one level at a time, then reverse the list of levels.
# Complexity: O(n) time and O(n) space including output.

from __future__ import annotations

from collections import deque


# TreeNode is supplied by LeetCode.
class Solution:
    def levelOrderBottom(self, root: TreeNode | None) -> list[list[int]]:
        if not root:
            return []
        result = []
        queue = deque([root])
        while queue:
            level = []
            for _ in range(len(queue)):
                node = queue.popleft()
                level.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            result.append(level)
        result.reverse()
        return result
