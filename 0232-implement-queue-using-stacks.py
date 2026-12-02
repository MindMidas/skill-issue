# 232. Implement Queue using Stacks
# Problem: https://leetcode.com/problems/implement-queue-using-stacks/
# Submitted: 2026-12-02 14:22 EST
# Intuition: Transferring between stacks reverses order to expose the oldest element.
# Approach: Push into one stack and drain it only when the output stack is empty.
# Complexity: O(1) amortized operations, O(n) worst-case pop/peek, O(n) space.

class MyQueue:
    def __init__(self):
        self.stack1 = []
        self.stack2 = []

    def _drain(self):
        if not self.stack2:
            while self.stack1:
                self.stack2.append(self.stack1.pop())

    def push(self, x: int) -> None:
        self.stack1.append(x)

    def pop(self) -> int:
        self._drain()
        return self.stack2.pop()

    def peek(self) -> int:
        self._drain()
        return self.stack2[-1]

    def empty(self) -> bool:
        return not self.stack1 and not self.stack2
