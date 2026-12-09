# 637. Average of Levels in Binary Tree
# Problem: https://leetcode.com/problems/average-of-levels-in-binary-tree/
# Submitted: 2026-12-09 16:44 EST
# Intuition: BFS groups the nodes whose values contribute to the same average.
# Approach: Process one queue level at a time and divide its sum by its size.
# Complexity: O(n) time and O(w + h) space including level averages.

from __future__ import annotations

from collections import deque


# TreeNode is supplied by LeetCode.
class Solution:
    def averageOfLevels(self, root: TreeNode | None) -> list[float]:
        result = []
        queue = deque([root])
        while queue:
            level = len(queue)
            avg = 0
            for _ in range(level):
                node = queue.popleft()
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
                avg += node.val
            avg = avg / level
            result.append(avg)
        return result
