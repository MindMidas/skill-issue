# 496. Next Greater Element I
# Problem: https://leetcode.com/problems/next-greater-element-i/
# Submitted: 2026-12-21 14:04 EST
# Intuition: A decreasing stack holds target values waiting for a greater value.
# Approach: Scan nums2, resolve smaller stacked targets, and return answers in nums1 insertion order.
# Complexity: O(len(nums1) + len(nums2)) time and O(len(nums1)) space.

class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        stack = []
        next_greater = {num: -1 for num in nums1}
        for num in nums2:
            while stack and stack[-1] < num:
                next_greater[stack.pop()] = num
            if num in next_greater:
                stack.append(num)
        return list(next_greater.values())
