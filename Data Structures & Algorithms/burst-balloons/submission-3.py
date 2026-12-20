class Solution:
    def maxCoins(self, nums: List[int]) -> int:

        memo = {}
        
        def dfs(numbers):

            if tuple(numbers) in memo:
                return memo[tuple(numbers)]

            res = 0
            
            for i in range(len(numbers)):
                a = numbers[i-1] if i-1 > -1 else 1
                b = numbers[i+1] if i+1 < len(numbers) else 1

                res = max(res, a * numbers[i] * b + dfs(numbers[0:i] + numbers[i+1:]))
            
            memo[tuple(numbers)] = res
            return res
        
        return dfs(nums)
