import heapq
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        
        data = nums[0:k]
        heapq.heapify(data)

        for i in range(k, len(nums)):

            if nums[i] > data[0]:
                heapq.heappushpop(data, nums[i])

        return data[0]
