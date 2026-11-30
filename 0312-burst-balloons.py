# 312. Burst Balloons
# Problem: https://leetcode.com/problems/burst-balloons/
# Submitted: 2026-11-30 12:45 EST
# Intuition: Choosing the last balloon in an interval fixes its two remaining neighbors.
# Approach: Pad with boundary ones and memoize the best score over every possible last balloon.
# Complexity: O(n^3) time and O(n^2) space.

class Solution:
    def maxCoins(self, nums: list[int]) -> int:
        nums = [1] + nums + [1]
        n = len(nums)
        memo = {}

        def dfs(left, right):
            if right - left == 1:
                return 0
            if (left, right) in memo:
                return memo[(left, right)]
            best = 0
            for i in range(left + 1, right):
                left_coins = dfs(left, i)
                right_coins = dfs(i, right)
                last_coins = nums[left] * nums[i] * nums[right]
                total = left_coins + right_coins + last_coins
                best = max(best, total)
            memo[(left, right)] = best
            return best

        return dfs(0, n - 1)
