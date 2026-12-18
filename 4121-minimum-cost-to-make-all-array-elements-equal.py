# 4121. Minimum Cost to Make All Array Elements Equal
# Problem: https://leetcode.com/problems/minimum-cost-to-make-all-array-elements-equal/
# Submitted: 2026-12-18 11:21 EST
# Intuition: Preserve an equal-valued run and replace the prefix and suffix around it.
# Approach: Scan maximal runs, require an interior pivot, and minimize value times replaced elements.
# Complexity: O(n) time and O(1) extra space.

class Solution:
    def minCost(self, nums: list[int]) -> int:
        n = len(nums)
        best = float("inf")
        left = 0
        while left < n:
            right = left
            while right < n - 1 and nums[right] == nums[right + 1]:
                right += 1
            if right > 0 and left < n - 1:
                prefix = nums[left] * left
                suffix = nums[right] * (n - 1 - right)
                best = min(best, suffix + prefix)
            left = right + 1
        return best
