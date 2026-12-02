class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        
        res = [[]]
        path = []

        def dfs(idx):

            if idx < len(nums):

                path.append(nums[idx])
                res.append(path[:])
                dfs(idx+1)
                path.pop()
                dfs(idx+1)
        
        dfs(0)

        return res
