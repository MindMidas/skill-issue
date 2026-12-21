# 1373. Maximum Sum BST in Binary Tree
# Problem: https://leetcode.com/problems/maximum-sum-bst-in-binary-tree/
# Submitted: 2026-12-21 12:48 EST
# Intuition: Subtree bounds and validity determine whether a parent can form a BST.
# Approach: Postorder DFS returns validity, sum, minimum, and maximum while tracking the best sum.
# Complexity: O(n) time and O(h) recursion space.

from __future__ import annotations


# TreeNode is supplied by LeetCode.
class Solution:
    def maxSumBST(self, root: TreeNode | None) -> int:
        best = 0

        def dfsPostOrder(node):
            nonlocal best
            if node is None:
                return True, 0, float("inf"), float("-inf")
            left_valid, left_total, left_min, left_max = dfsPostOrder(node.left)
            right_valid, right_total, right_min, right_max = dfsPostOrder(node.right)
            if left_valid and right_valid and left_max < node.val < right_min:
                total = left_total + right_total + node.val
                best = max(best, total)
                new_min = min(left_min, node.val)
                new_max = max(right_max, node.val)
                return True, total, new_min, new_max
            else:
                return False, 0, float("inf"), float("-inf")

        dfsPostOrder(root)
        return best
