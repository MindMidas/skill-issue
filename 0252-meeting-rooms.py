# 252. Meeting Rooms
# Problem: https://leetcode.com/problems/meeting-rooms/
# Submitted: 2026-12-09 16:56 EST
# Intuition: After sorting by start time, any overlap appears between neighboring meetings.
# Approach: Sort intervals and reject a meeting ending after the next one starts.
# Complexity: O(n log n) time and O(n) sorting space.

class Solution:
    def canAttendMeetings(self, intervals: list[list[int]]) -> bool:
        intervals.sort(key=lambda x: x[0])
        for i in range(len(intervals) - 1):
            if intervals[i][1] > intervals[i + 1][0]:
                return False
        return True
