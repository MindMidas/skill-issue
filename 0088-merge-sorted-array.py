# 88. Merge Sorted Array
# Problem: https://leetcode.com/problems/merge-sorted-array/
# Submitted: 2026-12-06 16:14 EST
# Intuition: Filling from the end prevents overwriting unused values in nums1.
# Approach: Compare the largest remaining values and write them backwards into nums1.
# Complexity: O(m + n) time and O(1) extra space.

class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        for i in range(m + n - 1, -1, -1):
            if m > 0 and n > 0:
                if nums1[m - 1] >= nums2[n - 1]:
                    nums1[i] = nums1[m - 1]
                    m -= 1
                else:
                    nums1[i] = nums2[n - 1]
                    n -= 1
            elif n > 0:
                nums1[i] = nums2[n - 1]
                n -= 1
            else:
                return
