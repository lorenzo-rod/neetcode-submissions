class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)

        if total % 2 != 0:
            return False
        
        target = total / 2

        def dfs(i, target):

            if target == 0:
                return True
            
            if i >= len(nums):
                return False
            
            if dfs(i+1, target - nums[i]):
                return True
            
            if dfs(i+1, target):
                return True
            
            return False
        
        return dfs(0, target)
