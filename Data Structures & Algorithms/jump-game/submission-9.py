class Solution:
    def canJump(self, nums: List[int]) -> bool:
        
        n = len(nums)
        end = n - 1

        for i in reversed(range(n)):

            if i + nums[i] >= end:
                end = i
        
        return end == 0
        