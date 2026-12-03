class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        
        nums.sort()
        res = [[]]
        subset = []

        def dfs(idx):

            if idx < len(nums):

                subset.append(nums[idx])
                res.append(subset[:])
                dfs(idx+1)
                subset.pop()

                while idx + 1 < len(nums) and nums[idx] == nums[idx+1]:
                    idx += 1
                
                dfs(idx+1)
        
        dfs(0)

        return res
