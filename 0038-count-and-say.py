# 38. Count and Say
# Problem: https://leetcode.com/problems/count-and-say/
# Submitted: 2026-12-03 17:49 EST
# Intuition: Describe each consecutive run in the previous term.
# Approach: Repeatedly scan runs and append their counts and digits to the next string.
# Complexity: O(sum(L_i^2)) worst-case time for string concatenation; O(max(L_i)) space.

class Solution:
    def countAndSay(self, n: int) -> str:
        s = "1"
        for _ in range(n - 1):
            s2 = ""
            prev = s[0]
            count = 1
            for j in range(1, len(s)):
                curr = s[j]
                if curr == prev:
                    count += 1
                else:
                    s2 += str(count) + prev
                    prev = curr
                    count = 1
            s2 += str(count) + prev
            s = s2
        return s
