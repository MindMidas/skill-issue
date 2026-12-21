# 508. Most Frequent Subtree Sum
# Problem: https://leetcode.com/problems/most-frequent-subtree-sum/
# Submitted: 2026-12-21 14:35 EST
# Intuition: Postorder traversal computes each subtree sum after its children.
# Approach: Count sums in a dictionary and return every sum tied for maximum frequency.
# Complexity: O(n) time and space.

from __future__ import annotations

from collections import defaultdict


# TreeNode is supplied by LeetCode.
class Solution:
    def findFrequentTreeSum(self, root: TreeNode | None) -> list[int]:
        sum_freq = defaultdict(int)

        def dfs(node):
            if node is None:
                return 0
            total = node.val + dfs(node.left) + dfs(node.right)
            sum_freq[total] += 1
            return total

        dfs(root)
        max_freq = max(sum_freq.values())
        return [total for total, freq in sum_freq.items() if freq == max_freq]
