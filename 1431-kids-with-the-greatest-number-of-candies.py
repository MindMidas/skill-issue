# 1431. Kids With the Greatest Number of Candies
# Problem: https://leetcode.com/problems/kids-with-the-greatest-number-of-candies/
# Submitted: 2026-12-09 21:26 EST
# Intuition: Compare each augmented candy count with the original maximum.
# Approach: Find the maximum once and overwrite each input value with its boolean result.
# Complexity: O(n) time and O(1) extra space; reuses candies as output.

class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        best = max(candies)
        for i in range(len(candies)):
            candies[i] = candies[i] + extraCandies >= best
        return candies
