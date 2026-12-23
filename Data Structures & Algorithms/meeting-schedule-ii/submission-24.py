"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""
from collections import defaultdict
class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        
        mp = defaultdict(int)
        count = res = 0

        for interval in intervals:
            mp[interval.start] += 1
            mp[interval.end] -= 1
        
        for key in sorted(mp.keys()):
            count += mp[key]
            res = max(count, res)

        return res
