import math
import heapq
class MedianFinder:

    def __init__(self):
        self.first_half = []
        self.second_half = []
        
    def addNum(self, num: int) -> None:
        limit1 = self.first_half[0] if self.first_half else math.inf
        limit2 = self.second_half[0] if self.second_half else - math.inf

        if num <= limit1:
            heapq.heappush_max(self.first_half, num)
        elif num >= limit2:
            heapq.heappush(self.second_half, num)
        elif limit1 < num < limit2:
            heapq.heappush_max(self.first_half, num)

        n1, n2 = len(self.first_half), len(self.second_half)

        if n1 - n2 > 1:
            a = heapq.heappop_max(self.first_half)
            heapq.heappush(self.second_half, a)
        elif n2 - n1 > 1:
            a = heapq.heappop(self.second_half)
            heapq.heappush_max(self.first_half, a)
        
        return

    def findMedian(self) -> float:
        n1, n2 = len(self.first_half), len(self.second_half)
        
        if n1 == n2:
            return (self.first_half[0] + self.second_half[0]) / 2
        
        if n1 > n2:
            return self.first_half[0]
        
        if n2 > n1:
            return self.second_half[0]
        