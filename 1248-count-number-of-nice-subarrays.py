# 1248. Count Number of Nice Subarrays
# Problem: https://leetcode.com/problems/count-number-of-nice-subarrays/
# Submitted: 2026-11-27 15:13 EST
# Intuition: With exactly k odds, every start through the first odd yields a valid subarray.
# Approach: Track odd indices in a deque and move left past the oldest odd when over capacity.
# Complexity: O(n) time and O(k) extra space.

from collections import deque


class Solution:
    def numberOfSubarrays(self, nums: list[int], k: int) -> int:
        left = 0
        odd_idx = deque()
        total = 0
        for right, num in enumerate(nums):
            if num % 2 == 1:
                odd_idx.append(right)
            if len(odd_idx) > k:
                left = odd_idx.popleft() + 1
            if len(odd_idx) == k:
                total += odd_idx[0] - left + 1
        return total
