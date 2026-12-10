# 345. Reverse Vowels of a String
# Problem: https://leetcode.com/problems/reverse-vowels-of-a-string/
# Submitted: 2026-12-09 21:36 EST
# Intuition: Swap the next vowel from each end while leaving consonants in place.
# Approach: Move two pointers inward to vowels, swap them in a character list, and join.
# Complexity: O(n) time and space.

class Solution:
    def reverseVowels(self, s: str) -> str:
        vowels = {'a', 'e', 'i', 'o', 'u', 'A', 'E', 'I', 'O', 'U'}
        left = 0
        right = len(s) - 1
        s = list(s)
        while left < right:
            while left < right and s[left] not in vowels:
                left += 1
            while right > left and s[right] not in vowels:
                right -= 1
            s[left], s[right] = s[right], s[left]
            left += 1
            right -= 1
        return "".join(s)
