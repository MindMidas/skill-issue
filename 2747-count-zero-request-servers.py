# 2747. Count Zero Request Servers
# Problem: https://leetcode.com/problems/count-zero-request-servers/
# Submitted: 2026-12-09 10:37 EST
# Intuition: Process query windows in time order so each log enters and leaves the window once.
# Approach: Sort logs and indexed queries, track request counts in the inclusive window, and subtract active servers.
# Complexity: O(L log L + Q log Q) time and O(L + Q + min(n, L)) space including sorting.

from collections import defaultdict
from typing import List


class Solution:
    def countServers(self, n: int, logs: List[List[int]], x: int, queries: List[int]) -> List[int]:
        logs.sort(key=lambda x: x[1])
        sorted_queries = sorted(enumerate(queries), key=lambda x: x[1])
        result = [0] * len(queries)
        left = right = 0
        freq = defaultdict(int)
        for i, q in sorted_queries:
            while right < len(logs) and logs[right][1] <= q:
                freq[logs[right][0]] += 1
                right += 1
            while left < right and logs[left][1] < q - x:
                freq[logs[left][0]] -= 1
                if freq[logs[left][0]] == 0:
                    del freq[logs[left][0]]
                left += 1
            result[i] = n - len(freq)
        return result
