# 480. Sliding Window Median
# Problem: https://leetcode.com/problems/sliding-window-median/
# Submitted: 2026-12-01 12:14 EST
# Intuition: Balanced lower and upper halves expose the median at their heap roots.
# Approach: Maintain two heaps with logical sizes and lazily remove expired window values.
# Complexity: O(n log n) worst-case time and O(n) space, since stale heap entries can accumulate.

import heapq
from collections import defaultdict


class Solution:
    def medianSlidingWindow(self, nums: list[int], k: int) -> list[float]:
        smaller_half = []
        larger_half = []
        delayed = defaultdict(int)
        s_size = 0
        l_size = 0
        result = []

        def lazyDeleteExpired(heap, is_smaller):
            while heap:
                val = -heap[0] if is_smaller else heap[0]
                if delayed[val] == 0:
                    break
                delayed[val] -= 1
                heapq.heappop(heap)

        for i, num in enumerate(nums):
            if not smaller_half or num <= -smaller_half[0]:
                heapq.heappush(smaller_half, -num)
                s_size += 1
            else:
                heapq.heappush(larger_half, num)
                l_size += 1
            if i >= k:
                to_remove = nums[i - k]
                delayed[to_remove] += 1
                if to_remove <= -smaller_half[0]:
                    s_size -= 1
                else:
                    l_size -= 1
            lazyDeleteExpired(smaller_half, True)
            lazyDeleteExpired(larger_half, False)
            while s_size > l_size + 1 or l_size > s_size:
                if s_size > l_size + 1:
                    val = -heapq.heappop(smaller_half)
                    heapq.heappush(larger_half, val)
                    s_size -= 1
                    l_size += 1
                else:
                    val = heapq.heappop(larger_half)
                    heapq.heappush(smaller_half, -val)
                    l_size -= 1
                    s_size += 1
                lazyDeleteExpired(smaller_half, True)
                lazyDeleteExpired(larger_half, False)
            if i >= k - 1:
                if k % 2 == 1:
                    result.append(float(-smaller_half[0]))
                else:
                    result.append((-smaller_half[0] + larger_half[0]) / 2)
        return result
