# 111. Minimum Depth of Binary Tree
# Problem: https://leetcode.com/problems/minimum-depth-of-binary-tree/
# Submitted: 2026-12-07 14:34 EST
# Intuition: The first leaf reached by BFS has minimum depth.
# Approach: Traverse the tree level by level and return as soon as a leaf is dequeued.
# Complexity: O(n) time and O(w) queue space for maximum width w.

from __future__ import annotations

from collections import deque


# TreeNode is supplied by LeetCode.
class Solution:
    def minDepth(self, root: TreeNode | None) -> int:
        if not root:
            return 0
        queue = deque([root])
        depth = 0
        while queue:
            depth += 1
            for _ in range(len(queue)):
                node = queue.popleft()
                if not node.left and not node.right:
                    return depth
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
