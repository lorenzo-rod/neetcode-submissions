class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        
        res = []
        combination = []

        def backtrack(idx, target):

            if target == 0:
                res.append(combination[:])
                return
            
            if idx >= len(nums) or target < 0:
                return
            
            combination.append(nums[idx])
            backtrack(idx, target - nums[idx])
            combination.pop()
            backtrack(idx + 1, target)

        backtrack(0, target)

        return res
