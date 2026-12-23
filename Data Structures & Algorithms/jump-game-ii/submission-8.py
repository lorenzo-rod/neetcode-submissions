class Solution:
    def jump(self, nums: List[int]) -> int:
        
        n = len(nums)
        memo = [-1] * n

        def dfs(i):

            if i >= n-1:
                return 0

            if memo[i] != -1:
                return memo[i]

            res = math.inf
            
            for j in range(1, nums[i] + 1):
                res = min(res, 1 + dfs(i+j))

            memo[i] = res
            return res
        
        return dfs(0)
