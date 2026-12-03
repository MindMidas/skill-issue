# 30. Substring with Concatenation of All Words
# Problem: https://leetcode.com/problems/substring-with-concatenation-of-all-words/
# Submitted: 2026-12-03 16:44 EST
# Intuition: A matching window has exactly the required frequency of each equal-length word.
# Approach: Scan each word offset with a fixed-size window and compare word counts.
# Complexity: O(M * W + S * W * (U + 1)) expected time, O(U * W + R) space.
# S = string length, M = word count, W = word length, U = unique words, R = results.

from collections import defaultdict
from typing import List


class Solution:
    def findSubstring(self, s: str, words: List[str]) -> List[int]:
        result = []
        n = sum(len(word) for word in words)
        word_len = len(words[0])
        freq = defaultdict(int)
        for word in words:
            freq[word] += 1
        left = 0
        right = n
        if n > len(s):
            return result
        for i in range(word_len):
            seen = defaultdict(int)
            left = i
            for right in range(i, len(s) - word_len + 1, word_len):
                word = s[right:right + word_len]
                seen[word] += 1
                if word not in freq:
                    seen.clear()
                    left = right + word_len
                    continue
                if (right + word_len - left) == n:
                    if seen == freq:
                        result.append(left)
                    remove = s[left:left + word_len]
                    seen[remove] -= 1
                    if seen[remove] == 0:
                        del seen[remove]
                    left += word_len
        return result
