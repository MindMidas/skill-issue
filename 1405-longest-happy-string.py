# 1405. Longest Happy String
# Problem: https://leetcode.com/problems/longest-happy-string/
# Submitted: 2026-11-28 16:35 EST
# Intuition: Use the most plentiful character unless it would create three in a row.
# Approach: Use a max heap of remaining counts, choosing the next character when blocked.
# Complexity: O(L^2) worst-case time with repeated string concatenation, O(L) space; heap size <= 3.

import heapq


class Solution:
    def longestDiverseString(self, a: int, b: int, c: int) -> str:
        heap = []
        for count, char in [(a, 'a'), (b, 'b'), (c, 'c')]:
            if count > 0:
                heapq.heappush(heap, (-count, char))
        s = ""
        while heap:
            count, char = heapq.heappop(heap)
            if len(s) >= 2:
                if s[-1] == char and s[-2] == char:
                    if heap:
                        new_count, new_char = heapq.heappop(heap)
                        heapq.heappush(heap, (count, char))
                        count = new_count
                        char = new_char
                    else:
                        return s
            s += char
            count += 1
            if count < 0:
                heapq.heappush(heap, (count, char))
        return s
