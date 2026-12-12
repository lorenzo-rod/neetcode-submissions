class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:

        n = len(nums)
        memo = [[-1 for _ in range(n)] for _ in range(n+1)]

        for j in range(n):
            memo[n][j] = 0
        
        for i in reversed(range(n)):
            for j in reversed(range(-1, i)):

                if nums[i] <= nums[j] and j != -1:
                    memo[i][j] = memo[i+1][j]
                else:
                    memo[i][j] = max(1 + memo[i+1][i], memo[i+1][j])
        
        return memo[0][-1]
