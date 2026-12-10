# 443. String Compression
# Problem: https://leetcode.com/problems/string-compression/
# Submitted: 2026-12-09 21:55 EST
# Intuition: Each consecutive run becomes its character and an optional decimal count.
# Approach: Read each run and write the compressed representation into the same array.
# Complexity: O(n) time and O(log n) temporary space for count digits.

class Solution:
    def compress(self, chars: list[str]) -> int:
        i = prev = 0
        while i < len(chars):
            j = i + 1
            count = 1
            while j < len(chars):
                if chars[j] != chars[i]:
                    break
                j += 1
                count += 1
            chars[prev] = chars[i]
            prev += 1
            if count > 1:
                count = str(count)
                for digit in count:
                    chars[prev] = digit
                    prev += 1
            i = j
        return prev
