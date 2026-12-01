# 2406. Divide Intervals Into Minimum Number of Groups
# Problem: https://leetcode.com/problems/divide-intervals-into-minimum-number-of-groups/
# Submitted: 2026-12-01 10:34 EST
# Intuition: Reuse a group only when its previous interval ends strictly before the new start.
# Approach: Sort intervals and track each group's latest end in a min heap.
# Complexity: O(n log n) time and O(n) space.

import heapq


class Solution:
    def minGroups(self, intervals: list[list[int]]) -> int:
        intervals.sort(key=lambda x: (x[0], x[1]))
        heap = []
        for left, right in intervals:
            if heap and heap[0] < left:
                heapq.heappop(heap)
            heapq.heappush(heap, right)
        return len(heap)
