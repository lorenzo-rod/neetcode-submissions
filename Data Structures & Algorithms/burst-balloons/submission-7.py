class Solution:
    def maxCoins(self, nums: List[int]) -> int:

        memo = {}
        
        def dfs(nums):

            if not nums:
                return 0
            
            if tuple(nums) in memo:
                return memo[tuple(nums)]

            res = 0

            for i in range(len(nums)):
                left = nums[i-1] if i-1 > -1 else 1
                right = nums[i+1] if i+1 < len(nums) else 1
                res = max(res, left * nums[i] * right + dfs(nums[:i] + nums[i+1:]))
            
            memo[tuple(nums)] = res
            return res
        
        return dfs(nums)
