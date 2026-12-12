class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:

        n = len(nums)
        memo = [[-1 for _ in range(n)] for _ in range(n+1)]

        for j in range(n):
            memo[n][j] = 0
        
        for i in reversed(range(n)):
            for j in reversed(range(-1, n)):

                if nums[i] <= nums[j] and j != -1:
                    memo[i][j] = memo[i+1][j]
                else:
                    memo[i][j] = max(1 + memo[i+1][i], memo[i+1][j])
        
        return memo[0][-1]

        
        def dfs(i, j):
            
            if memo[i][j] != -1:
                return memo[i][j]
            
            if nums[i] <= nums[j] and j != -1:
                memo[i][j] = dfs(i+1, j)
                return memo[i][j]
            else:
                memo[i][j] = max(1 + dfs(i+1, i), dfs(i+1, j))
                return memo[i][j]
        
        return dfs(0, -1)
