# 144. Binary Tree Preorder Traversal
# Problem: https://leetcode.com/problems/binary-tree-preorder-traversal/
# Submitted: 2026-12-08 11:11 EST
# Intuition: Temporary predecessor threads let traversal return to a parent without a stack.
# Approach: Visit nodes on first encounter during Morris traversal and restore each temporary thread.
# Complexity: O(n) time and O(1) auxiliary space excluding O(n) output.

from __future__ import annotations

# TreeNode is supplied by LeetCode.
class Solution:
    def preorderTraversal(self, root: TreeNode | None) -> list[int]:
        result = []
        curr = root
        while curr:
            if not curr.left:
                result.append(curr.val)
                curr = curr.right
            else:
                pred = curr.left
                while pred.right and pred.right != curr:
                    pred = pred.right
                if not pred.right:
                    pred.right = curr
                    result.append(curr.val)
                    curr = curr.left
                else:
                    pred.right = None
                    curr = curr.right
        return result
