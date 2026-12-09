# 844. Backspace String Compare
# Problem: https://leetcode.com/problems/backspace-string-compare/
# Submitted: 2026-12-09 12:54 EST
# Intuition: Scanning backwards lets pending backspaces skip deleted characters without building strings.
# Approach: Advance two reverse pointers past backspaces and compare surviving characters.
# Complexity: O(m + n) time and O(1) extra space.

class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        s_del = 0
        t_del = 0
        i = len(s) - 1
        j = len(t) - 1
        while i >= 0 or j >= 0:
            while i >= 0:
                if s[i] == '#':
                    s_del += 1
                elif s_del > 0:
                    s_del -= 1
                else:
                    break
                i -= 1
            while j >= 0:
                if t[j] == '#':
                    t_del += 1
                elif t_del > 0:
                    t_del -= 1
                else:
                    break
                j -= 1
            if i < 0 and j < 0:
                break
            elif i >= 0 and j >= 0 and s[i] == t[j]:
                i -= 1
                j -= 1
            else:
                return False
        return True
