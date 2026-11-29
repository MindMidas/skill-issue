# 108. Convert Sorted Array to Binary Search Tree
# Problem: https://leetcode.com/problems/convert-sorted-array-to-binary-search-tree/
# Submitted: 2026-11-29 09:54 EST
# Intuition: Choosing each middle element keeps the two subtrees balanced.
# Approach: Recursively build left and right subtrees from index ranges.
# Complexity: O(n) time, O(log n) auxiliary stack space, and O(n) output space.

from __future__ import annotations

# TreeNode is supplied by LeetCode.
class Solution:
    def sortedArrayToBST(self, nums: list[int]) -> TreeNode | None:
        def dfs(left, right):
            if left > right:
                return None
            mid = (left + right) // 2
            root = TreeNode(nums[mid])
            root.left = dfs(left, mid - 1)
            root.right = dfs(mid + 1, right)
            return root

        return dfs(0, len(nums) - 1)
