# 2243. Calculate Digit Sum of a String
# Problem: https://leetcode.com/problems/calculate-digit-sum-of-a-string/
# Submitted: 2026-12-14 11:19 EST
# Intuition: Each round replaces every group of at most k digits by its digit sum.
# Approach: Build and join the group sums repeatedly until the string has at most k digits.
# Complexity: O(sum of round lengths) time and O(n) space.

class Solution:
    def digitSum(self, s: str, k: int) -> str:
        while len(s) > k:
            result = []
            for left in range(0, len(s), k):
                group = s[left:left + k]
                total = sum(map(int, group))
                result.append(str(total))
            s = "".join(result)
        return s
