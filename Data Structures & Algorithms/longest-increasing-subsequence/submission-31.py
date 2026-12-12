class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:

        n = len(nums)
        memo = {}
        
        def dfs(i, prev):

            if i >= n:
                return 0
            
            if (i, prev) in memo:
                return memo[(i, prev)]
            
            if nums[i] <= prev:
                memo[(i, prev)] = dfs(i+1, prev)
                return memo[(i, prev)]
            else:
                memo[(i, prev)] = max(1 + dfs(i+1, nums[i]), dfs(i+1, prev))
                return memo[(i, prev)]
        
        return dfs(0, -1001)
