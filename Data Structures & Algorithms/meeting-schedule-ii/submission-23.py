"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        
        maximum = 0
        res = count = 0

        for interval in intervals:   
            maximum = max(maximum, interval.end)

        occupances = [0] * (maximum + 1)

        for interval in intervals:
            occupances[interval.start] += 1
            occupances[interval.end] -= 1
        
        for n in occupances:
            count += n
            res = max(count, res)

        return res
