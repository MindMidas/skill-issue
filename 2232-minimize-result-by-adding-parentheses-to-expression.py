# 2232. Minimize Result by Adding Parentheses to Expression
# Problem: https://leetcode.com/problems/minimize-result-by-adding-parentheses-to-expression/
# Submitted: 2026-12-14 11:58 EST
# Intuition: Try every pair of parentheses enclosing the plus sign.
# Approach: DFS over inward-moving boundaries, memoize visited pairs, and evaluate outer multipliers.
# Complexity: O(n^3) time for slicing and conversion, O(n^2) space for visited boundary pairs.

class Solution:
    def minimizeResult(self, expression: str) -> str:
        visited = set()
        best = float("inf")
        result = None

        def dfs(i, j):
            nonlocal best, result
            if expression[i] == "+" or expression[j] == "+":
                return
            if (i, j) in visited:
                return
            visited.add((i, j))
            left = expression[:i]
            right = expression[j + 1:]
            inside = expression[i:j + 1]
            a, b = inside.split("+")
            total = int(right or "1") * (int(a) + int(b)) * int(left or "1")
            if total < best:
                result = left + "(" + inside + ")" + right
                best = total
            dfs(i + 1, j)
            dfs(i, j - 1)

        dfs(0, len(expression) - 1)
        return result
