# 101. Symmetric Tree
# Problem: https://leetcode.com/problems/symmetric-tree/
# Submitted: 2026-11-30 13:47 EST
# Intuition: Mirrored nodes must have equal values and mirrored children.
# Approach: Compare nodes from opposite deque ends and add their children in mirrored order.
# Complexity: O(n) time and O(h) extra space for this depth-first deque traversal.

from __future__ import annotations

from collections import deque

# TreeNode is supplied by LeetCode.
class Solution:
    def isSymmetric(self, root: TreeNode | None) -> bool:
        queue = deque([root.left, root.right])
        while queue:
            left = queue.popleft()
            right = queue.pop()
            if not left and not right:
                continue
            if not left or not right:
                return False
            if left.val != right.val:
                return False
            queue.appendleft(left.right)
            queue.appendleft(left.left)
            queue.append(right.left)
            queue.append(right.right)
        return True
