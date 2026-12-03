# 109. Convert Sorted List to Binary Search Tree
# Problem: https://leetcode.com/problems/convert-sorted-list-to-binary-search-tree/
# Submitted: 2026-12-03 11:09 EST
# Intuition: Choose each sublist midpoint as the root to keep the tree balanced.
# Approach: Find the midpoint with slow/fast pointers, split the list, and recurse.
# Complexity: O(n log n) time, O(log n) auxiliary space, O(n) output space; mutates the list.

from __future__ import annotations

# ListNode and TreeNode are supplied by LeetCode.
class Solution:
    def sortedListToBST(self, head: ListNode | None) -> TreeNode | None:
        def dfs(node):
            if not node:
                return None
            if not node.next:
                return TreeNode(node.val)
            prev = node
            mid = node
            fast = node
            while fast and fast.next:
                prev = mid
                mid = mid.next
                fast = fast.next.next
            prev.next = None
            left_head = node
            right_head = mid.next
            root = TreeNode(mid.val)
            root.left = dfs(left_head)
            root.right = dfs(right_head)
            return root

        return dfs(head)
