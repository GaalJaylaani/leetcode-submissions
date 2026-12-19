class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda x:x[1])
        removed = 0
        prev = float('-inf')
        for interval in intervals:
            start = interval[0]
            end = interval[1]
            if start >= prev:
                prev = end
            else:
                removed += 1
        return removed