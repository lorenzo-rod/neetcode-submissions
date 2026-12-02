class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        combination = []

        def dfs(idx, target):
            if target < 0 or idx == len(nums):
                return

            if target == 0:
                res.append(combination[:])
                return
            
            combination.append(nums[idx])
            dfs(idx, target - nums[idx])
            combination.pop()
            dfs(idx + 1, target)
        
        dfs(0, target)

        return res
