# 1920. Build Array from Permutation
# Problem: https://leetcode.com/problems/build-array-from-permutation/
# Submitted: 2026-12-20 12:04 EST
# Intuition: Each value supplies the index for the corresponding output value.
# Approach: Append nums[num] for each num while preserving the original array.
# Complexity: O(n) time and O(n) output space; O(1) auxiliary space.

class Solution:
    def buildArray(self, nums: list[int]) -> list[int]:
        # Goal: return an array where result[i] = nums[nums[i]].
        # Rules: nums is a zero-based permutation and the original values are needed.
        # Intuition: use each num as an index and store its value in a separate list.

        result = []

        for num in nums:
            # follow the index stored at this position
            result.append(nums[num])

        return result
