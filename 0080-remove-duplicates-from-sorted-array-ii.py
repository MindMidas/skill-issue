# 80. Remove Duplicates from Sorted Array II
# Problem: https://leetcode.com/problems/remove-duplicates-from-sorted-array-ii/
# Submitted: 2026-12-06 10:54 EST
# Intuition: Retain at most two values from each sorted run and reuse holes left by extras.
# Approach: Track run frequency, mark excess copies with None, and compact later values into earlier holes.
# Complexity: O(n) time and O(1) extra space.

class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        k = len(nums)
        curr = None
        freq = None
        prev = None
        for i, num in enumerate(nums):
            if curr is None or curr != num:
                curr = num
                freq = 1
            else:
                freq += 1
            if freq > 2:
                nums[i] = None
                if prev is None:
                    prev = i
                k -= 1
            if prev is not None and nums[i] is not None:
                nums[prev] = num
                nums[i] = None
                prev += 1
        return k
