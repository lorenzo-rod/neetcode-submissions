class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:

        n = len(nums)
        memo = {}
        
        def dfs(i, j):

            if i >= n:
                return 0
            
            if (i, j) in memo:
                return memo[(i, j)]
            
            if nums[i] <= nums[j] and j != -1:
                memo[(i, j)] = dfs(i+1, j)
                return memo[(i, j)]
            else:
                memo[(i, j)] = max(1 + dfs(i+1, i), dfs(i+1, j))
                return memo[(i, j)]
        
        return dfs(0, -1)
