# 43. Multiply Strings
# Problem: https://leetcode.com/problems/multiply-strings/
# Submitted: 2026-12-03 18:47 EST
# Intuition: Use grade-school multiplication and add each shifted partial product.
# Approach: Multiply one digit at a time with carries, then add digit strings with carries.
# Complexity: O(m * n) time and O(m + n) space.

class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        a = num1 if len(num1) <= len(num2) else num2
        b = num2 if len(num1) <= len(num2) else num1
        answer = "0"
        for i in range(len(a) - 1, -1, -1):
            v1 = int(a[i])
            carry = 0
            mult_result = [0] * (len(b) + 1)
            for j in range(len(b) - 1, -1, -1):
                v2 = int(b[j])
                product = (v1 * v2) + carry
                digit = product % 10
                carry = product // 10
                mult_result[j + 1] = digit
            mult_result[0] = carry
            mult_result = "".join(str(digit) for digit in mult_result)
            mult_result = mult_result.lstrip("0") or "0"
            mult_result += "0" * (len(a) - i - 1)
            add_result = [0] * (max(len(answer), len(mult_result)) + 1)
            carry = 0
            for i in range(len(add_result) - 2, -1, -1):
                k = len(add_result) - 1 - i
                v1 = int(answer[-k]) if k <= len(answer) else 0
                v2 = int(mult_result[-k]) if k <= len(mult_result) else 0
                add = (v1 + v2) + carry
                digit = add % 10
                carry = add // 10
                add_result[i + 1] = digit
            add_result[0] = carry
            add_result = "".join(str(digit) for digit in add_result)
            add_result = add_result.lstrip("0") or "0"
            answer = add_result
        return answer
