# 1239. Maximum Length of a Concatenated String with Unique Characters
# Problem: https://leetcode.com/problems/maximum-length-of-a-concatenated-string-with-unique-characters/
# Submitted: 2026-11-27 17:09 EST
# Intuition: Only include strings with unique characters that do not overlap the current set.
# Approach: Filter internally duplicated strings, then backtrack over include and skip choices.
# Complexity: O(S + 26 * 2^m) time and O(26 * m) recursion space for m valid strings and S input characters.

class Solution:
    def maxLength(self, arr: list[str]) -> int:
        valid = []
        for s in arr:
            chars = set(s)
            if len(s) == len(chars):
                valid.append(chars)

        def dfs(i, used):
            if i == len(valid):
                return len(used)
            include = 0
            if not (used & valid[i]):
                new_used = used | valid[i]
                include = dfs(i + 1, new_used)
            skip = dfs(i + 1, used)
            return max(include, skip)

        return dfs(0, set())
