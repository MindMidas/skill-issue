# 392. Is Subsequence
# Problem: https://leetcode.com/problems/is-subsequence/
# Submitted: 2026-12-09 13:23 EST
# Intuition: Match the next required character as early as possible in the larger string.
# Approach: Scan t once while advancing a pointer through s on matching characters.
# Complexity: O(len(t)) time and O(1) extra space.

class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        if len(s) == 0:
            return True
        i = 0
        for char in t:
            if char == s[i]:
                i += 1
                if i == len(s):
                    return True
        return False
