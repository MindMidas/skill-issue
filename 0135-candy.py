# 135. Candy
# Problem: https://leetcode.com/problems/candy/
# Submitted: 2026-12-02 14:36 EST
# Intuition: Each child must satisfy the constraints from both neighbors.
# Approach: Assign candies in a forward pass, then enforce right-neighbor constraints backwards.
# Complexity: O(n) time and space.

class Solution:
    def candy(self, ratings: list[int]) -> int:
        n = len(ratings)
        min_candies = [1] * n
        for i in range(1, n):
            if ratings[i] > ratings[i - 1]:
                min_candies[i] = min_candies[i - 1] + 1
        for i in range(n - 2, -1, -1):
            if ratings[i] > ratings[i + 1]:
                min_candies[i] = max(min_candies[i], min_candies[i + 1] + 1)
        return sum(min_candies)
