class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        
        res = [[]]
        n = len(nums)
        subset = []

        def dfs(i):

            if i < n:

                subset.append(nums[i])
                res.append(subset[:])
                dfs(i+1)
                subset.pop()
                dfs(i+1)

        dfs(0)
        return res
        