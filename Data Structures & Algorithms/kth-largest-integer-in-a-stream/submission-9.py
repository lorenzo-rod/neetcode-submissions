import heapq
class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.data = nums
        heapq.heapify(self.data)

    def add(self, val: int) -> int:
        heapq.heappush(self.data, val)
        while len(self.data) > self.k:
            heapq.heappop(self.data)
        return self.data[0]
        
