class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        
        res = [[]]
        subset = []

        def dfs(idx):

            if idx < len(nums):

                subset.append(nums[idx])
                res.append(subset[:])
                dfs(idx+1)
                subset.pop()
                dfs(idx+1)
            
        dfs(0)

        return res
