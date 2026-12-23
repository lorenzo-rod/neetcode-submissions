class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        res = []
        
        for i, interval in enumerate(intervals):
            start, end = interval[0], interval[1]
            if end < newInterval[0]:
                res.append([start, end])
            elif start > newInterval[1]:
                res.append(newInterval)
                return res + intervals[i:]
            else:
                newInterval = [min(start, newInterval[0]), max(end, newInterval[1])]

        res.append(newInterval)
        return res
        