class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        
        n = len(nums)
        memo = {}
        
        def dfs(i, j):

            if i >= n:
                return 0
            
            if (i, j) in memo:
                return memo[(i, j)]
    
            res = 0

            if j == -1 or nums[i] > nums[j]:
                res = max(1 + dfs(i+1, i), dfs(i+1, j))
            else:
                res = dfs(i+1, j)
            
            memo[(i, j)] = res
            return res

        return dfs(0, -1)
