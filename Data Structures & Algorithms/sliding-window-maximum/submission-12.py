from collections import deque
import math
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        
        q = deque()
        n = len(nums)

        for i in range(k):
            while q and nums[i] > nums[q[-1]]:
                q.pop()
            q.append(i)

        res = [-math.inf] * (n - k + 1)
        res[0] = nums[q[0]]

        for i in range(k, n):
            while q and q[0] <= i - k:
                q.popleft()

            while q and nums[i] > nums[q[-1]]:
                q.pop()
            q.append(i)

            res[i - k + 1] = nums[q[0]]

        return res
