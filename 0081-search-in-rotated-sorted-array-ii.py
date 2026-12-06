# 81. Search in Rotated Sorted Array II
# Problem: https://leetcode.com/problems/search-in-rotated-sorted-array-ii/
# Submitted: 2026-12-06 12:58 EST
# Intuition: Use the sorted half to narrow the search, shrinking equal endpoints when ambiguous.
# Approach: Binary search with a duplicate-endpoint case and tests for which half contains the target.
# Complexity: O(n) worst-case time due to duplicates and O(1) extra space.

class Solution:
    def search(self, nums: list[int], target: int) -> bool:
        left = 0
        right = len(nums) - 1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return True
            if nums[left] == nums[mid] == nums[right]:
                left += 1
                right -= 1
                continue
            if nums[left] <= nums[mid]:
                if nums[left] <= target < nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1
            else:
                if nums[mid] < target <= nums[right]:
                    left = mid + 1
                else:
                    right = mid - 1
        return False
