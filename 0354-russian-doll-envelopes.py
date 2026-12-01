# 354. Russian Doll Envelopes
# Problem: https://leetcode.com/problems/russian-doll-envelopes/
# Submitted: 2026-12-01 10:09 EST
# Intuition: After sorting widths, nesting becomes a strictly increasing height subsequence.
# Approach: Sort equal widths by decreasing height and binary search the LIS tails array.
# Complexity: O(n log n) time and O(n) space.

class Solution:
    def maxEnvelopes(self, envelopes: list[list[int]]) -> int:
        envelopes.sort(key=lambda x: (x[0], -x[1]))
        heights = [h for w, h in envelopes]
        tails = []
        for h in heights:
            if not tails or h > tails[-1]:
                tails.append(h)
            else:
                left = 0
                right = len(tails) - 1
                while left <= right:
                    mid = (left + right) // 2
                    if tails[mid] < h:
                        left = mid + 1
                    else:
                        right = mid - 1
                tails[left] = h
        return len(tails)
