# 145. Binary Tree Postorder Traversal
# Problem: https://leetcode.com/problems/binary-tree-postorder-traversal/
# Submitted: 2026-12-08 11:50 EST
# Intuition: Reversing root-right-left order produces left-right-root order.
# Approach: Use mirrored Morris traversal with temporary left threads, restore them, then reverse output.
# Complexity: O(n) time and O(1) auxiliary space excluding O(n) output.

from __future__ import annotations

# TreeNode is supplied by LeetCode.
class Solution:
    def postorderTraversal(self, root: TreeNode | None) -> list[int]:
        result = []
        curr = root
        while curr:
            if not curr.right:
                result.append(curr.val)
                curr = curr.left
            else:
                pred = curr.right
                while pred.left and pred.left != curr:
                    pred = pred.left
                if not pred.left:
                    pred.left = curr
                    result.append(curr.val)
                    curr = curr.right
                else:
                    pred.left = None
                    curr = curr.left
        result.reverse()
        return result
