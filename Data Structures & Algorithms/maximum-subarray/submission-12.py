class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        
        total = 0
        res = nums[0]

        for num in nums:
            res = max(total + num, res)
            total = max(total + num, 0)
        
        return res
