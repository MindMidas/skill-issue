# 442. Find All Duplicates in an Array
# Problem: https://leetcode.com/problems/find-all-duplicates-in-an-array/
# Submitted: 2026-12-02 14:05 EST
# Intuition: Each value has a target slot; finding it already occupied reveals a duplicate.
# Approach: Cyclically place values, recording duplicates and marking their extra copies with zero.
# Complexity: O(n) time and O(1) auxiliary space excluding output; mutates nums.

class Solution:
    def findDuplicates(self, nums: list[int]) -> list[int]:
        i = 0
        result = []
        while i < len(nums):
            target = nums[i] - 1
            if nums[i] == 0 or target == i:
                i += 1
            elif nums[target] == nums[i]:
                result.append(nums[i])
                nums[i] = 0
                i += 1
            else:
                nums[i], nums[target] = nums[target], nums[i]
        return result
