# 99. Recover Binary Search Tree
# Problem: https://leetcode.com/problems/recover-binary-search-tree/
# Submitted: 2026-12-07 10:54 EST
# Intuition: Swapped BST values create one or two inversions in inorder traversal.
# Approach: Use Morris inorder traversal to find the misplaced nodes, restore threads, and swap values.
# Complexity: O(n) time and O(1) extra space.

from __future__ import annotations

# TreeNode is supplied by LeetCode.
class Solution:
    def recoverTree(self, root: TreeNode | None) -> None:
        curr = root
        prev = first = second = None
        while curr:
            if curr.left is None:
                if prev is not None and prev.val > curr.val:
                    if first is None:
                        first = prev
                    second = curr
                prev = curr
                curr = curr.right
            else:
                pred = curr.left
                while pred.right is not None and pred.right != curr:
                    pred = pred.right
                if pred.right is None:
                    pred.right = curr
                    curr = curr.left
                else:
                    pred.right = None
                    if prev is not None and prev.val > curr.val:
                        if first is None:
                            first = prev
                        second = curr
                    prev = curr
                    curr = curr.right
        first.val, second.val = second.val, first.val
