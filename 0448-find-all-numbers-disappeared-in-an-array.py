# 448. Find All Numbers Disappeared in an Array
# Problem: https://leetcode.com/problems/find-all-numbers-disappeared-in-an-array/
# Submitted: 2026-12-09 12:05 EST
# Intuition: Placing each value at its matching index reveals missing values in the remaining slots.
# Approach: Cyclically swap values into place, then collect indices whose expected values are absent.
# Complexity: O(n) time and O(1) auxiliary space excluding output; mutates nums.

class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        result = []
        n = len(nums)
        i = 0
        while i < n:
            num = nums[i]
            target = num - 1
            if i != target and num != nums[target]:
                nums[i], nums[target] = nums[target], nums[i]
            else:
                i += 1
        for i, num in enumerate(nums):
            if i + 1 != num:
                result.append(i + 1)
        return result
