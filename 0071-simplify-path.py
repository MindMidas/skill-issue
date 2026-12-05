# 71. Simplify Path
# Problem: https://leetcode.com/problems/simplify-path/
# Submitted: 2026-12-05 17:12 EST
# Intuition: A stack represents the directories remaining in the canonical path.
# Approach: Split at slashes, ignore empty and dot components, and pop for parent components.
# Complexity: O(n) time and space.

class Solution:
    def simplifyPath(self, path: str) -> str:
        stack = []
        parts = path.split("/")
        for part in parts:
            if part == "..":
                if stack:
                    stack.pop()
            elif part in (".", ""):
                continue
            else:
                stack.append(part)
        return "/" + "/".join(stack)
