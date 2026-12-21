# 3360. Stone Removal Game
# Problem: https://leetcode.com/problems/stone-removal-game/
# Submitted: 2026-12-21 11:54 EST
# Intuition: Simulate alternating turns until the current player cannot remove enough stones.
# Approach: Start at ten stones, decrease the required removal each turn, and track the player.
# Complexity: O(1) time and space under the n <= 50 constraint.

class Solution:
    def canAliceWin(self, n: int) -> bool:
        turn = 10
        alice = True
        while n >= turn:
            alice = not alice
            n -= turn
            turn -= 1
        return not alice
