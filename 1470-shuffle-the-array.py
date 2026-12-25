# 1470. Shuffle the Array
# Problem: https://leetcode.com/problems/shuffle-the-array/
# Submitted: 2026-12-25 13:28 EST
# Intuition: Pair each first-half value with its corresponding second-half value.
# Approach: Append nums[i] and nums[n + i] for each index in the first half.
# Complexity: O(n) time and output space; O(1) auxiliary space.

from typing import List


class Solution:
    def shuffle(self, nums: List[int], n: int) -> List[int]:
        result = []
        for i in range(n):
            result.append(nums[i])
            result.append(nums[n + i])
        return result
