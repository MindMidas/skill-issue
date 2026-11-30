# 2542. Maximum Subsequence Score
# Problem: https://leetcode.com/problems/maximum-subsequence-score/
# Submitted: 2026-11-30 13:29 EST
# Intuition: Descending nums2 values provide candidate minimums for the selected indices.
# Approach: Sort paired values and keep the k largest nums1 values in a min heap with their sum.
# Complexity: O(n log n + n log k) time and O(n + k) space.

import heapq


class Solution:
    def maxScore(self, nums1: list[int], nums2: list[int], k: int) -> int:
        pairs = sorted(list(zip(nums1, nums2)), key=lambda x: -x[1])
        heap = []
        best = 0
        total = 0
        for n1, n2 in pairs:
            heapq.heappush(heap, n1)
            total += n1
            if len(heap) > k:
                total -= heapq.heappop(heap)
            if len(heap) == k:
                best = max(best, total * n2)
        return best
