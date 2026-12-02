# 179. Largest Number
# Problem: https://leetcode.com/problems/largest-number/
# Submitted: 2026-12-02 13:25 EST
# Intuition: Order two numbers by which concatenation is larger.
# Approach: Sort with a concatenation comparator, join, and collapse all-zero input.
# Complexity: O(n log n * d) time and O(n * d) space for at most d digits per number.

from functools import cmp_to_key


class Solution:
    def largestNumber(self, nums: list[int]) -> str:
        def compare(a, b):
            a = str(a)
            b = str(b)
            if a + b > b + a:
                return -1
            elif b + a > a + b:
                return 1
            else:
                return 0

        nums.sort(key=cmp_to_key(compare))
        result = "".join(map(str, nums))
        if result[0] == "0":
            return "0"
        return result
