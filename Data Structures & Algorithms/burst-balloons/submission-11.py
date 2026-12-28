class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        
        nums = [1] + nums + [1]
        memo = {}

        def dfs(l, r):

            if l > r:
                return 0

            if (l, r) in memo:
                return memo[(l, r)]
            
            res = 0

            for i in range(l, r+1):
                a = dfs(l, i-1)
                b = nums[l-1] * nums[i] * nums[r+1]
                c = dfs(i+1, r)
                res = max(res, a + b + c)
            
            memo[(l, r)] = res
            return res
        
        return dfs(1, len(nums) - 2)
