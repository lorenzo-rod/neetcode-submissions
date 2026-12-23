class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        
        res = nums[0]
        total = 0

        for num in nums:

            total += num
            res = max(total, res)
            total = max(0, total)

        return res
