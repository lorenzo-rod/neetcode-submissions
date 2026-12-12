class Solution:
    def rob(self, nums: List[int]) -> int:
        
        n = len(nums)
        dp = 0
        dp_1, dp_2 = 0, 0

        for i in reversed(range(n)):

            dp = max(nums[i] + dp_2, dp_1)
            dp_2, dp_1 = dp_1, dp
        
        return dp
