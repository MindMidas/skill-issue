# 2461. Maximum Sum of Distinct Subarrays With Length K
# Problem: https://leetcode.com/problems/maximum-sum-of-distinct-subarrays-with-length-k/
# Submitted: 2026-11-27 11:30 EST
# Intuition: Keep a unique sliding window with at most k elements.
# Approach: Track indices, a set, and the sum; shrink past duplicates or excess length.
# Complexity: O(n) time and O(k) extra space.

class Solution:
    def maximumSubarraySum(self, nums: list[int], k: int) -> int:
        idx = {}
        seen = set()
        best = 0
        left = 0
        curr_sum = 0
        for right, num in enumerate(nums):
            if (right - left + 1) > k:
                curr_sum -= nums[left]
                seen.remove(nums[left])
                del idx[nums[left]]
                left += 1
            if num in seen:
                upto = idx[num]
                while left <= upto:
                    old = nums[left]
                    curr_sum -= old
                    seen.remove(old)
                    del idx[old]
                    left += 1
            curr_sum += num
            seen.add(num)
            idx[num] = right
            if len(seen) == k:
                best = max(best, curr_sum)
        return best
