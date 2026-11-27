# 173. Binary Search Tree Iterator
# Problem: https://leetcode.com/problems/binary-search-tree-iterator/
# Submitted: 2026-11-27 16:26 EST
# Intuition: A lazy inorder traversal produces BST values in sorted order.
# Approach: Stack the leftmost path; pop the next node and push the left path of its right subtree.
# Complexity: O(h) initialization and space, O(1) amortized next(), O(1) hasNext().

from __future__ import annotations

# TreeNode is supplied by LeetCode.
class BSTIterator:
    def __init__(self, root: TreeNode | None):
        self.stack = []
        while root:
            self.stack.append(root)
            root = root.left

    def next(self) -> int:
        node = self.stack.pop()
        val = node.val
        if node.right:
            node = node.right
            while node:
                self.stack.append(node)
                node = node.left
        return val

    def hasNext(self) -> bool:
        return bool(self.stack)
