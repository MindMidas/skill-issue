# 300. Longest Increasing Subsequence
# Problem: https://leetcode.com/problems/longest-increasing-subsequence/
# Submitted: 2026-12-23 13:04 EST
# Intuition: Extend any earlier increasing subsequence ending with a smaller value.
# Approach: Store the best length ending at each index and check every preceding index.
# Complexity: O(n^2) time and O(n) space.

class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        n = len(nums)
        dp = [1] * n
        for i in range(n):
            for j in range(i):
                if nums[i] > nums[j]:
                    dp[i] = max(dp[i], dp[j] + 1)
        return max(dp)
