# 1768. Merge Strings Alternately
# Problem: https://leetcode.com/problems/merge-strings-alternately/
# Submitted: 2026-12-09 20:34 EST
# Intuition: Take each available character from the first word and then the second.
# Approach: Scan to the longer word length, append available characters, and join the result.
# Complexity: O(m + n) time and space.

class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        result = []
        for i in range(max(len(word1), len(word2))):
            if i < len(word1):
                result.append(word1[i])
            if i < len(word2):
                result.append(word2[i])
        return "".join(result)
