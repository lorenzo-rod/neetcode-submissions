class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)

        if total % 2 != 0:
            return False
        
        target = total / 2
        memo = {}

        def dfs(i, target):

            if target == 0:
                return True
            
            if i >= len(nums):
                return False
            
            if (i, target) in memo:
                return memo[(i, target)]
            
            if dfs(i+1, target - nums[i]):
                memo[(i, target)] = True
                return True
            
            if dfs(i+1, target):
                memo[(i, target)] = True
                return True
            
            memo[(i, target)] = False
            return False
        
        return dfs(0, target)
