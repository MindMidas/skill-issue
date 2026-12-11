# 271. Encode and Decode Strings
# Problem: https://leetcode.com/problems/encode-and-decode-strings/
# Submitted: 2026-12-11 16:01 EST
# Intuition: Length prefixes distinguish payload characters from delimiters.
# Approach: Encode each string as length#payload; decode a length then read exactly that many characters.
# Complexity: O(N + sum(d_i^2)) time and O(N) space; d_i counts digits in a length prefix.

from typing import List


class Codec:
    def encode(self, strs: List[str]) -> str:
        encoded = []
        for s in strs:
            size = len(s)
            encoded.append(f"{size}#")
            encoded.append(s)
        return "".join(encoded)

    def decode(self, s: str) -> List[str]:
        decoded = []
        n = len(s)
        i = 0
        size = ""
        while i < n:
            while s[i] != '#':
                size += s[i]
                i += 1
            i += 1
            decoded.append(s[i:i + int(size)])
            i += int(size)
            size = ""
        return decoded
